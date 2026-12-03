package com.group6.healthcare.clinic.seed;

import com.group6.healthcare.clinic.entity.Doctor;
import com.group6.healthcare.clinic.entity.DoctorScheduleTemplate;
import com.group6.healthcare.clinic.entity.DoctorSlot;
import com.group6.healthcare.clinic.entity.Hospital;
import com.group6.healthcare.clinic.repository.DoctorRepository;
import com.group6.healthcare.clinic.repository.DoctorScheduleTemplateRepository;
import com.group6.healthcare.clinic.repository.DoctorSlotRepository;
import com.group6.healthcare.clinic.repository.HospitalRepository;
import com.group6.healthcare.clinic.service.SlotGeneratorService;
import com.group6.healthcare.user.entity.User;
import com.group6.healthcare.user.repository.UserRepository;
import org.apache.commons.csv.CSVFormat;
import org.apache.commons.csv.CSVParser;
import org.apache.commons.csv.CSVRecord;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.test.util.ReflectionTestUtils;

import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.StringReader;
import java.math.BigDecimal;
import java.net.URL;
import java.net.URLConnection;
import java.net.URLStreamHandler;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.OffsetDateTime;
import java.util.List;
import java.util.Optional;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

class FinalSeedCsvAndBranchSweepTest {

    @Test
    void coversHospitalCsvRowNormalizationAndSeedRunnerBackfill() throws Exception {
        HospitalCsvLoader loader = new HospitalCsvLoader();

        String csv = "Hospital_Name,Address_Original_First_Line,District,State,Pincode,Telephone,Mobile_Number,Specialties\n"
                + "0,Addr,City,State,110001,123,0,NA\n"
                + "NA,Addr,City,State,110001,0,987,Cardio\n"
                + "City Care,Addr,City,State,110001,0,987,Cardio\n";
        try (CSVParser parser = new CSVParser(new StringReader(csv),
                CSVFormat.DEFAULT.builder().setHeader().setSkipHeaderRecord(true).build())) {
            List<CSVRecord> records = parser.getRecords();
            assertNull(ReflectionTestUtils.invokeMethod(loader, "toHospital", records.get(0)));
            assertNull(ReflectionTestUtils.invokeMethod(loader, "toHospital", records.get(1)));
            Hospital valid = ReflectionTestUtils.invokeMethod(loader, "toHospital", records.get(2));
            assertEquals("City Care", valid.getName());
        }
        assertNull(ReflectionTestUtils.invokeMethod(loader, "cleanOrNull", (String) null));

        // Existing doctors backfilled cleanly in ClinicSeedRunner
        HospitalRepository hRepo = mock(HospitalRepository.class);
        UserRepository uRepo = mock(UserRepository.class);
        DoctorRepository dRepo = mock(DoctorRepository.class);
        DoctorScheduleTemplateRepository tRepo = mock(DoctorScheduleTemplateRepository.class);
        DoctorSlotRepository sRepo = mock(DoctorSlotRepository.class);
        PasswordEncoder encoder = mock(PasswordEncoder.class);

        UUID hId = UUID.randomUUID();
        when(hRepo.findFirstByNameIgnoreCase(any())).thenReturn(
                Optional.of(Hospital.builder().id(hId).name("PulseCare Hospital").build()));
        when(uRepo.findByEmailIgnoreCase(any())).thenReturn(Optional.of(User.builder().id(UUID.randomUUID()).build()));
        when(encoder.encode(any())).thenReturn("enc");

        Doctor staleDoc = Doctor.builder()
                .id(UUID.randomUUID())
                .fullName("Dr. Aditya Krishnamurthy, MD Psych")
                .specialty("Psychiatry")
                .hospital("Old Hospital Name")
                .userId(null)
                .hospitalId(null)
                .reviewCount(null)
                .avatarUrl("https://example.com/stale-avatar.png")
                .rating(BigDecimal.valueOf(4.82))
                .build();
        when(dRepo.findAll()).thenReturn(List.of(staleDoc));
        when(dRepo.save(any())).thenAnswer(inv -> inv.getArgument(0));
        when(tRepo.findByDoctorIdOrderByDayOfWeekAscStartTimeAsc(any())).thenReturn(List.of(
                DoctorScheduleTemplate.builder().dayOfWeek(1).slotDurationMinutes(30).build()));
        when(sRepo.findOpenSlots(any(), any())).thenReturn(List.of(
                DoctorSlot.builder().slotAt(OffsetDateTime.now().plusDays(1)).build()));

        SlotGeneratorService slotGen = mock(SlotGeneratorService.class);
        ClinicSeedRunner runner = new ClinicSeedRunner();
        runner.seed(dRepo, sRepo, tRepo, slotGen, uRepo, hRepo, encoder);
        assertEquals(18, staleDoc.getReviewCount());
        assertNull(staleDoc.getAvatarUrl());

        // SeedDoctor with null loginEmail -> covers 188, 206, 219
        var noEmailSeed = new ClinicSeedRunner.SeedDoctor(
                "Dr. No Email", "General Medicine", "PulseCare Hospital", "https://example.com/a.png",
                BigDecimal.valueOf(4.5), null);
        when(dRepo.findAll()).thenReturn(List.of());
        runner.seed(List.of(noEmailSeed), dRepo, sRepo, tRepo, slotGen, uRepo, hRepo, encoder);

        Doctor existingNoUser = Doctor.builder()
                .id(UUID.randomUUID())
                .fullName("Dr. No Email")
                .specialty("General Medicine")
                .hospital("PulseCare Hospital")
                .userId(null)
                .hospitalId(hId)
                .reviewCount(5)
                .build();
        when(dRepo.findAll()).thenReturn(List.of(existingNoUser));
        runner.seed(List.of(noEmailSeed), dRepo, sRepo, tRepo, slotGen, uRepo, hRepo, encoder);
    }

    @Test
    void coversHospitalCsvMissingFileBlankBatchAndErrorBranches(@TempDir Path tempDir) throws Exception {
        HospitalCsvLoader loader = new HospitalCsvLoader();
        HospitalRepository emptyRepo = mock(HospitalRepository.class);
        when(emptyRepo.count()).thenReturn(0L);

        ClassLoader orig = Thread.currentThread().getContextClassLoader();
        try {
            // 1. Resource does not exist
            Thread.currentThread().setContextClassLoader(new ClassLoader(orig) {
                @Override
                public URL getResource(String name) {
                    if ("seed/hospitals.csv".equals(name)) {
                        return null;
                    }
                    return super.getResource(name);
                }
            });
            loader.load(emptyRepo);

            // 2. Existing resource containing only invalid rows (h == null, batch.isEmpty())
            Path blankCsv = tempDir.resolve("blank-hospitals.csv");
            Files.writeString(blankCsv, "Hospital_Name,Address_Original_First_Line,District,State,Pincode,Telephone,Mobile_Number,Specialties\n0,Addr,City,ST,110001,0,0,NA\n");
            URL blankUrl = blankCsv.toUri().toURL();
            Thread.currentThread().setContextClassLoader(new ClassLoader(orig) {
                @Override
                public URL getResource(String name) {
                    if ("seed/hospitals.csv".equals(name)) {
                        return blankUrl;
                    }
                    return super.getResource(name);
                }
            });
            loader.load(emptyRepo);

            // 3. Valid URL whose stream throws IOException -> catch IllegalStateException
            URL brokenUrl = URL.of(java.net.URI.create("memory://localhost/hospitals.csv"), new URLStreamHandler() {
                @Override
                protected URLConnection openConnection(URL u) {
                    return new URLConnection(u) {
                        @Override
                        public void connect() throws IOException {
                            throw new IOException("disk read error");
                        }

                        @Override
                        public InputStream getInputStream() throws IOException {
                            throw new IOException("stream error");
                        }
                    };
                }
            });
            Thread.currentThread().setContextClassLoader(new ClassLoader(orig) {
                @Override
                public URL getResource(String name) {
                    if ("seed/hospitals.csv".equals(name)) {
                        return brokenUrl;
                    }
                    return super.getResource(name);
                }
            });
            assertThrows(IllegalStateException.class, () -> loader.load(emptyRepo));
        } finally {
            Thread.currentThread().setContextClassLoader(orig);
        }
    }
}

