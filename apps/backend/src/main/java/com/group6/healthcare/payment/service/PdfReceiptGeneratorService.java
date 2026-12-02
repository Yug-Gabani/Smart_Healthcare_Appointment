package com.group6.healthcare.payment.service;

import com.group6.healthcare.payment.event.PaymentSuccessEvent;
import com.lowagie.text.Document;
import com.lowagie.text.Element;
import com.lowagie.text.Font;
import com.lowagie.text.FontFactory;
import com.lowagie.text.PageSize;
import com.lowagie.text.Paragraph;
import com.lowagie.text.Phrase;
import com.lowagie.text.Rectangle;
import com.lowagie.text.pdf.PdfPCell;
import com.lowagie.text.pdf.PdfPTable;
import com.lowagie.text.pdf.PdfWriter;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.awt.Color;
import java.io.ByteArrayOutputStream;
import java.time.ZoneId;
import java.time.format.DateTimeFormatter;

@Service
public class PdfReceiptGeneratorService {

    private static final Logger log = LoggerFactory.getLogger(PdfReceiptGeneratorService.class);

    private static final Color DEEP_TEAL = new Color(11, 63, 58);
    private static final Color BRAND_TEAL = new Color(15, 118, 110);
    private static final Color ACCENT_MINT = new Color(20, 184, 166);
    private static final Color SOFT_MINT_BG = new Color(240, 253, 250);
    private static final Color SOFT_MINT_TEXT = new Color(204, 251, 241);
    private static final Color DARK_SLATE = new Color(15, 23, 42);
    private static final Color BODY_SLATE = new Color(51, 65, 85);
    private static final Color MUTED_TEXT = new Color(100, 116, 139);
    private static final Color ZEBRA_BG = new Color(248, 250, 252);
    private static final Color BORDER_COLOR = new Color(213, 229, 225);
    private static final Color GREEN_BADGE_BG = new Color(220, 252, 231);
    private static final Color GREEN_BADGE_BORDER = new Color(134, 239, 172);
    private static final Color GREEN_BADGE_TEXT = new Color(22, 101, 52);

    private static final DateTimeFormatter DATE_FORMATTER =
            DateTimeFormatter.ofPattern("dd MMM yyyy, hh:mm a 'IST'").withZone(ZoneId.of("Asia/Kolkata"));

    public byte[] generateReceiptPdf(PaymentSuccessEvent event) {
        try (ByteArrayOutputStream out = new ByteArrayOutputStream()) {
            // Preserve strict numeric formatting (null amountPaise triggers wrapped error)
            String formattedAmount = String.format("Rs. %,.2f", event.amountPaise() / 100.0);

            Document document = new Document(PageSize.A4, 34, 34, 30, 30);
            PdfWriter.getInstance(document, out);
            document.open();

            Font crestFont = FontFactory.getFont(FontFactory.HELVETICA_BOLD, 16, DEEP_TEAL);
            Font headerTitleFont = FontFactory.getFont(FontFactory.HELVETICA_BOLD, 16, Color.WHITE);
            Font headerSubFont = FontFactory.getFont(FontFactory.HELVETICA, 9, SOFT_MINT_TEXT);
            Font headerInvFont = FontFactory.getFont(FontFactory.HELVETICA_BOLD, 11, Color.WHITE);
            Font headerTagFont = FontFactory.getFont(FontFactory.HELVETICA_BOLD, 8, ACCENT_MINT);

            Font sectionFont = FontFactory.getFont(FontFactory.HELVETICA_BOLD, 9, BRAND_TEAL);
            Font labelFont = FontFactory.getFont(FontFactory.HELVETICA_BOLD, 8, MUTED_TEXT);
            Font boldText = FontFactory.getFont(FontFactory.HELVETICA_BOLD, 10, DARK_SLATE);
            Font tealBold = FontFactory.getFont(FontFactory.HELVETICA_BOLD, 11, BRAND_TEAL);
            Font regularText = FontFactory.getFont(FontFactory.HELVETICA, 9.5f, BODY_SLATE);
            Font mutedTextFont = FontFactory.getFont(FontFactory.HELVETICA, 8.5f, MUTED_TEXT);
            Font tableHeadFont = FontFactory.getFont(FontFactory.HELVETICA_BOLD, 9, Color.WHITE);
            Font badgeFont = FontFactory.getFont(FontFactory.HELVETICA_BOLD, 9.5f, GREEN_BADGE_TEXT);
            Font stampTitleFont = FontFactory.getFont(FontFactory.HELVETICA_BOLD, 9.5f, BRAND_TEAL);

            String rawOrderId = event.razorpayOrderId();
            String orderId = rawOrderId != null ? rawOrderId : "N/A";
            String paymentId = event.razorpayPaymentId() != null ? event.razorpayPaymentId() : "N/A";
            String invoiceId = "INV-" + (rawOrderId != null ? rawOrderId.replace("order_", "") : "GEN");
            String confirmedDate = event.timestamp() != null ? DATE_FORMATTER.format(event.timestamp()) : "N/A";
            String patientName = textOrDefault(event.patientName(), "Patient");
            String userEmail = textOrDefault(event.userEmail(), "N/A");
            String phone = textOrDefault(event.phoneNumber(), "N/A");
            String doctorName = textOrDefault(event.doctorName(), "PulseCare Medical Specialist");
            String slotStr = textOrDefault(event.slotTime(), "Today 02:00 PM");
            String currency = textOrDefault(event.currency(), "INR");

            // 1. TOP ACCENT STRIPE + DEEP TEAL BRAND HEADER
            PdfPTable accentBar = new PdfPTable(1);
            accentBar.setWidthPercentage(100);
            PdfPCell stripe = new PdfPCell(new Phrase(" "));
            stripe.setFixedHeight(4f);
            stripe.setBackgroundColor(ACCENT_MINT);
            stripe.setBorder(Rectangle.NO_BORDER);
            accentBar.addCell(stripe);
            document.add(accentBar);

            PdfPTable headerTable = new PdfPTable(2);
            headerTable.setWidthPercentage(100);
            headerTable.setWidths(new float[]{64f, 36f});

            PdfPCell bannerLeft = new PdfPCell();
            bannerLeft.setBackgroundColor(DEEP_TEAL);
            bannerLeft.setPadding(16);
            bannerLeft.setBorder(Rectangle.NO_BORDER);
            bannerLeft.setVerticalAlignment(Element.ALIGN_MIDDLE);

            PdfPTable brandLockup = new PdfPTable(2);
            brandLockup.setWidthPercentage(100);
            brandLockup.setWidths(new float[]{12f, 88f});

            PdfPCell emblemCell = new PdfPCell(new Phrase("+", crestFont));
            emblemCell.setBackgroundColor(ACCENT_MINT);
            emblemCell.setFixedHeight(28f);
            emblemCell.setHorizontalAlignment(Element.ALIGN_CENTER);
            emblemCell.setVerticalAlignment(Element.ALIGN_MIDDLE);
            emblemCell.setBorder(Rectangle.NO_BORDER);
            brandLockup.addCell(emblemCell);

            PdfPCell titleStack = new PdfPCell();
            titleStack.setBackgroundColor(DEEP_TEAL);
            titleStack.setBorder(Rectangle.NO_BORDER);
            titleStack.setPaddingLeft(10);
            titleStack.setPaddingTop(0);
            titleStack.setVerticalAlignment(Element.ALIGN_MIDDLE);
            Paragraph title = new Paragraph("PULSECARE HEALTH SYSTEMS", headerTitleFont);
            Paragraph subTitle = new Paragraph("Official Medical Tax Invoice & Consultation Pass", headerSubFont);
            subTitle.setSpacingBefore(2);
            titleStack.addElement(title);
            titleStack.addElement(subTitle);
            brandLockup.addCell(titleStack);

            bannerLeft.addElement(brandLockup);
            headerTable.addCell(bannerLeft);

            PdfPCell bannerRight = new PdfPCell();
            bannerRight.setBackgroundColor(DEEP_TEAL);
            bannerRight.setPadding(16);
            bannerRight.setBorder(Rectangle.NO_BORDER);
            bannerRight.setHorizontalAlignment(Element.ALIGN_RIGHT);
            bannerRight.setVerticalAlignment(Element.ALIGN_MIDDLE);

            Paragraph taxTag = new Paragraph("TAX INVOICE  |  SAC 999312", headerTagFont);
            taxTag.setAlignment(Element.ALIGN_RIGHT);
            Paragraph invNum = new Paragraph(invoiceId, headerInvFont);
            invNum.setAlignment(Element.ALIGN_RIGHT);
            invNum.setSpacingBefore(3);
            Paragraph orgGst = new Paragraph("GSTIN: 27AABCP1234F1Z8\nDigital Clinical Infrastructure", headerSubFont);
            orgGst.setAlignment(Element.ALIGN_RIGHT);
            orgGst.setSpacingBefore(2);
            bannerRight.addElement(taxTag);
            bannerRight.addElement(invNum);
            bannerRight.addElement(orgGst);
            headerTable.addCell(bannerRight);

            document.add(headerTable);
            addSpacer(document, 10f);

            // 2. FOUR-CARD KPI SUMMARY RIBBON
            PdfPTable kpiBar = new PdfPTable(4);
            kpiBar.setWidthPercentage(100);
            kpiBar.setWidths(new float[]{24f, 32f, 22f, 22f});

            kpiBar.addCell(createKpiCell("STATUS", "PAID & VERIFIED", labelFont, badgeFont, GREEN_BADGE_BG, GREEN_BADGE_BORDER, Element.ALIGN_LEFT));
            kpiBar.addCell(createKpiCell("CONFIRMED AT", confirmedDate, labelFont, boldText, ZEBRA_BG, BORDER_COLOR, Element.ALIGN_LEFT));
            kpiBar.addCell(createKpiCell("PAYMENT GATEWAY", "Razorpay (" + currency + ")", labelFont, boldText, ZEBRA_BG, BORDER_COLOR, Element.ALIGN_LEFT));
            kpiBar.addCell(createKpiCell("TOTAL PAID", formattedAmount, labelFont, tealBold, SOFT_MINT_BG, BRAND_TEAL, Element.ALIGN_RIGHT));

            document.add(kpiBar);
            addSpacer(document, 10f);

            // 3. TWO-COLUMN PATIENT & CONSULTATION DETAILS WITH GUTTER
            PdfPTable gridTable = new PdfPTable(3);
            gridTable.setWidthPercentage(100);
            gridTable.setWidths(new float[]{48.5f, 3f, 48.5f});

            PdfPCell patientCell = createAccentCard();
            Paragraph patientHeader = new Paragraph("BILLED TO / PATIENT", sectionFont);
            patientHeader.setSpacingAfter(6);
            patientCell.addElement(patientHeader);
            patientCell.addElement(new Paragraph(patientName, boldText));
            addMetaLine(patientCell, "Email: " + userEmail, regularText);
            addMetaLine(patientCell, "Phone / WhatsApp: " + phone, regularText);
            addMetaLine(patientCell, "Billing Scope: Outpatient Consultation", mutedTextFont);
            gridTable.addCell(patientCell);

            PdfPCell gutter = new PdfPCell(new Phrase(""));
            gutter.setBorder(Rectangle.NO_BORDER);
            gridTable.addCell(gutter);

            PdfPCell doctorCell = createAccentCard();
            Paragraph doctorHeader = new Paragraph("CONSULTATION SCHEDULE", sectionFont);
            doctorHeader.setSpacingAfter(6);
            doctorCell.addElement(doctorHeader);
            doctorCell.addElement(new Paragraph(doctorName, boldText));
            addMetaLine(doctorCell, "Slot: " + slotStr, tealBold);
            addMetaLine(doctorCell, "Department: Telehealth & Outpatient Care", regularText);
            addMetaLine(doctorCell, "Check-In: Opens 15 min prior in App", mutedTextFont);
            gridTable.addCell(doctorCell);

            document.add(gridTable);
            addSpacer(document, 12f);

            // 4. ITEMIZED FINANCIAL LEDGER
            PdfPTable itemTable = new PdfPTable(4);
            itemTable.setWidthPercentage(100);
            itemTable.setWidths(new float[]{52f, 12f, 16f, 20f});

            String[] headers = {"SERVICE DESCRIPTION", "QTY", "RATE (" + currency + ")", "TOTAL (" + currency + ")"};
            for (int idx = 0; idx < headers.length; idx++) {
                PdfPCell cell = new PdfPCell(new Phrase(headers[idx], tableHeadFont));
                cell.setBackgroundColor(DEEP_TEAL);
                cell.setPaddingTop(9);
                cell.setPaddingBottom(9);
                cell.setPaddingLeft(10);
                cell.setPaddingRight(10);
                cell.setBorderColor(DEEP_TEAL);
                if (idx > 0) cell.setHorizontalAlignment(Element.ALIGN_RIGHT);
                itemTable.addCell(cell);
            }

            addLedgerRow(itemTable, "Specialist Doctor Consultation & Clinical Review (SAC 999312)", "1", formattedAmount, formattedAmount, Color.WHITE, false);
            addLedgerRow(itemTable, "PulseCare Digital Platform & Secure Checkout Fee", "1", "Rs. 0.00", "Rs. 0.00 (Waived)", ZEBRA_BG, false);
            addLedgerRow(itemTable, "Central GST (CGST @ 0.00% - Exempt under Notif. 12/2017)", "-", "0.00%", "Rs. 0.00", Color.WHITE, false);
            addLedgerRow(itemTable, "State GST (SGST @ 0.00% - Exempt under Notif. 12/2017)", "-", "0.00%", "Rs. 0.00", ZEBRA_BG, false);
            addLedgerRow(itemTable, "NET AMOUNT PAID (" + currency + ")", "", "", formattedAmount, SOFT_MINT_BG, true);

            document.add(itemTable);
            addSpacer(document, 12f);

            // 5. DUAL-PANEL VERIFICATION AUDIT & DIGITAL SIGNATURE SEAL
            PdfPTable bottomTable = new PdfPTable(3);
            bottomTable.setWidthPercentage(100);
            bottomTable.setWidths(new float[]{65f, 3f, 32f});

            PdfPCell auditCell = new PdfPCell();
            auditCell.setPadding(12);
            auditCell.setBackgroundColor(ZEBRA_BG);
            auditCell.setBorderColor(BORDER_COLOR);
            Paragraph auditHeader = new Paragraph("PAYMENT AUDIT TRAIL & INSURANCE ELIGIBILITY", sectionFont);
            auditHeader.setSpacingAfter(5);
            auditCell.addElement(auditHeader);
            addMetaLine(auditCell, "Razorpay Order ID:   " + orderId, regularText);
            addMetaLine(auditCell, "Razorpay Payment ID: " + paymentId, regularText);
            addMetaLine(auditCell, "Event Pipeline: PulseCare Verified Outbox (" + currency + ")", mutedTextFont);
            addMetaLine(auditCell, "Insurance Claim Note: Eligible for OPD & Telehealth medical insurance reimbursement under applicable policy terms.", regularText);
            bottomTable.addCell(auditCell);

            PdfPCell bottomGutter = new PdfPCell(new Phrase(""));
            bottomGutter.setBorder(Rectangle.NO_BORDER);
            bottomTable.addCell(bottomGutter);

            PdfPCell stampCell = new PdfPCell();
            stampCell.setPadding(12);
            stampCell.setBackgroundColor(SOFT_MINT_BG);
            stampCell.setBorderColor(BRAND_TEAL);
            stampCell.setBorderWidth(1.5f);
            stampCell.setHorizontalAlignment(Element.ALIGN_CENTER);
            stampCell.setVerticalAlignment(Element.ALIGN_MIDDLE);
            Paragraph sealTop = new Paragraph("DIGITALLY VERIFIED", stampTitleFont);
            sealTop.setAlignment(Element.ALIGN_CENTER);
            Paragraph sealMid = new Paragraph("AUTHORIZED E-RECEIPT\nHMAC-SHA256 Checked", boldText);
            sealMid.setAlignment(Element.ALIGN_CENTER);
            sealMid.setSpacingBefore(6);
            Paragraph sealFoot = new Paragraph("No Physical Signature Needed\nIT Act 2000 Compliant", mutedTextFont);
            sealFoot.setAlignment(Element.ALIGN_CENTER);
            sealFoot.setSpacingBefore(6);
            stampCell.addElement(sealTop);
            stampCell.addElement(sealMid);
            stampCell.addElement(sealFoot);
            bottomTable.addCell(stampCell);

            document.add(bottomTable);
            addSpacer(document, 12f);

            Paragraph footer = new Paragraph(
                    "PulseCare Health Systems  |  24x7 Digital Clinical Care  |  Support: pulsecareappointment@gmail.com",
                    mutedTextFont);
            footer.setAlignment(Element.ALIGN_CENTER);
            document.add(footer);

            document.close();
            log.info("Successfully generated medical PDF receipt for order {}", rawOrderId);
            return out.toByteArray();
        } catch (Exception ex) {
            log.error("Failed to generate PDF receipt for event {}: {}", event.razorpayOrderId(), ex.getMessage(), ex);
            throw new RuntimeException("Error generating receipt PDF", ex);
        }
    }

    private PdfPCell createKpiCell(String label, String value, Font labelFont, Font valueFont, Color bg, Color borderColor, int align) {
        PdfPCell cell = new PdfPCell();
        cell.setBackgroundColor(bg);
        cell.setBorderColor(borderColor);
        cell.setPaddingTop(8);
        cell.setPaddingBottom(8);
        cell.setPaddingLeft(10);
        cell.setPaddingRight(10);
        Paragraph lbl = new Paragraph(label, labelFont);
        lbl.setAlignment(align);
        Paragraph val = new Paragraph(value, valueFont);
        val.setAlignment(align);
        val.setSpacingBefore(3);
        cell.addElement(lbl);
        cell.addElement(val);
        return cell;
    }

    private PdfPCell createAccentCard() {
        PdfPCell card = new PdfPCell();
        card.setPadding(12);
        card.setBackgroundColor(ZEBRA_BG);
        card.setBorderColor(BORDER_COLOR);
        card.setBorderColorTop(BRAND_TEAL);
        card.setBorderWidthTop(2.2f);
        return card;
    }

    private void addMetaLine(PdfPCell cell, String text, Font font) {
        Paragraph p = new Paragraph(text, font);
        p.setSpacingBefore(3);
        cell.addElement(p);
    }

    private void addSpacer(Document doc, float points) throws Exception {
        Paragraph p = new Paragraph(" ");
        p.setLeading(points);
        p.setSpacingAfter(0);
        doc.add(p);
    }

    private static String textOrDefault(String value, String fallback) {
        return (value != null && !value.isBlank()) ? value.trim() : fallback;
    }

    private void addLedgerRow(PdfPTable table, String desc, String qty, String rate, String total, Color bg, boolean isTotal) {
        Font descFont = isTotal ? FontFactory.getFont(FontFactory.HELVETICA_BOLD, 10, DEEP_TEAL)
                : FontFactory.getFont(FontFactory.HELVETICA, 9, BODY_SLATE);
        Font numFont = isTotal ? FontFactory.getFont(FontFactory.HELVETICA_BOLD, 10, DEEP_TEAL)
                : FontFactory.getFont(FontFactory.HELVETICA, 9, DARK_SLATE);

        String[] cols = {desc, qty, rate, total};
        for (int i = 0; i < cols.length; i++) {
            PdfPCell c = new PdfPCell(new Phrase(cols[i], i == 0 ? descFont : numFont));
            c.setBackgroundColor(bg);
            c.setPaddingTop(8);
            c.setPaddingBottom(8);
            c.setPaddingLeft(10);
            c.setPaddingRight(10);
            c.setBorderColor(BORDER_COLOR);
            if (isTotal) {
                c.setBorderColorTop(BRAND_TEAL);
                c.setBorderWidthTop(1.5f);
            }
            if (i > 0) c.setHorizontalAlignment(Element.ALIGN_RIGHT);
            table.addCell(c);
        }
    }
}
