// @ts-nocheck
function stryNS_9fa48() {
  var g = typeof globalThis === 'object' && globalThis && globalThis.Math === Math && globalThis || new Function("return this")();
  var ns = g.__stryker__ || (g.__stryker__ = {});
  if (ns.activeMutant === undefined && g.process && g.process.env && g.process.env.__STRYKER_ACTIVE_MUTANT__) {
    ns.activeMutant = g.process.env.__STRYKER_ACTIVE_MUTANT__;
  }
  function retrieveNS() {
    return ns;
  }
  stryNS_9fa48 = retrieveNS;
  return retrieveNS();
}
stryNS_9fa48();
function stryCov_9fa48() {
  var ns = stryNS_9fa48();
  var cov = ns.mutantCoverage || (ns.mutantCoverage = {
    static: {},
    perTest: {}
  });
  function cover() {
    var c = cov.static;
    if (ns.currentTestId) {
      c = cov.perTest[ns.currentTestId] = cov.perTest[ns.currentTestId] || {};
    }
    var a = arguments;
    for (var i = 0; i < a.length; i++) {
      c[a[i]] = (c[a[i]] || 0) + 1;
    }
  }
  stryCov_9fa48 = cover;
  cover.apply(null, arguments);
}
function stryMutAct_9fa48(id) {
  var ns = stryNS_9fa48();
  function isActive(id) {
    if (ns.activeMutant === id) {
      if (ns.hitCount !== void 0 && ++ns.hitCount > ns.hitLimit) {
        throw new Error('Stryker: Hit count limit reached (' + ns.hitCount + ')');
      }
      return true;
    }
    return false;
  }
  stryMutAct_9fa48 = isActive;
  return isActive(id);
}
import type { AppointmentStatus } from '../types';
export type EffectiveStatusKey = 'LIVE_NOW' | 'UPCOMING' | 'COMPLETED' | 'CANCELLED' | 'EXPIRED' | 'NO_SHOW';
export interface EffectiveStatusDetails {
  key: EffectiveStatusKey;
  label: string;
  badgeColor: string;
  badgeBg: string;
  badgeBorder: string;
  timeContext: string;
  canJoinCall: boolean;
  canCancel: boolean;
  isPast: boolean;
  description: string;
}

/**
 * Checks if an appointment's scheduled consultation window has completely elapsed
 * without having been completed or cancelled.
 *
 * An appointment is considered expired if:
 * 1. Its status is explicitly 'EXPIRED' or 'NO_SHOW', OR
 * 2. Its status is still 'BOOKED' or 'CONFIRMED' but the slot time (+ 45 mins grace period)
 *    is in the past.
 */
export function isAppointmentExpired(slotAt?: string, status?: AppointmentStatus | string): boolean {
  if (stryMutAct_9fa48("1150")) {
    {}
  } else {
    stryCov_9fa48("1150");
    if (stryMutAct_9fa48("1153") ? status === 'EXPIRED' && status === 'NO_SHOW' : stryMutAct_9fa48("1152") ? false : stryMutAct_9fa48("1151") ? true : (stryCov_9fa48("1151", "1152", "1153"), (stryMutAct_9fa48("1155") ? status !== 'EXPIRED' : stryMutAct_9fa48("1154") ? false : (stryCov_9fa48("1154", "1155"), status === (stryMutAct_9fa48("1156") ? "" : (stryCov_9fa48("1156"), 'EXPIRED')))) || (stryMutAct_9fa48("1158") ? status !== 'NO_SHOW' : stryMutAct_9fa48("1157") ? false : (stryCov_9fa48("1157", "1158"), status === (stryMutAct_9fa48("1159") ? "" : (stryCov_9fa48("1159"), 'NO_SHOW')))))) return stryMutAct_9fa48("1160") ? false : (stryCov_9fa48("1160"), true);
    if (stryMutAct_9fa48("1163") ? status === 'COMPLETED' && status === 'CANCELLED' : stryMutAct_9fa48("1162") ? false : stryMutAct_9fa48("1161") ? true : (stryCov_9fa48("1161", "1162", "1163"), (stryMutAct_9fa48("1165") ? status !== 'COMPLETED' : stryMutAct_9fa48("1164") ? false : (stryCov_9fa48("1164", "1165"), status === (stryMutAct_9fa48("1166") ? "" : (stryCov_9fa48("1166"), 'COMPLETED')))) || (stryMutAct_9fa48("1168") ? status !== 'CANCELLED' : stryMutAct_9fa48("1167") ? false : (stryCov_9fa48("1167", "1168"), status === (stryMutAct_9fa48("1169") ? "" : (stryCov_9fa48("1169"), 'CANCELLED')))))) return stryMutAct_9fa48("1170") ? true : (stryCov_9fa48("1170"), false);
    if (stryMutAct_9fa48("1173") ? false : stryMutAct_9fa48("1172") ? true : stryMutAct_9fa48("1171") ? slotAt : (stryCov_9fa48("1171", "1172", "1173"), !slotAt)) return stryMutAct_9fa48("1174") ? true : (stryCov_9fa48("1174"), false);
    const slotTime = new Date(slotAt).getTime();
    if (stryMutAct_9fa48("1176") ? false : stryMutAct_9fa48("1175") ? true : (stryCov_9fa48("1175", "1176"), isNaN(slotTime))) return stryMutAct_9fa48("1177") ? true : (stryCov_9fa48("1177"), false);

    // 45 minutes consultation window allowance
    const gracePeriodMs = stryMutAct_9fa48("1178") ? 45 * 60 / 1000 : (stryCov_9fa48("1178"), (stryMutAct_9fa48("1179") ? 45 / 60 : (stryCov_9fa48("1179"), 45 * 60)) * 1000);
    return stryMutAct_9fa48("1183") ? Date.now() <= slotTime + gracePeriodMs : stryMutAct_9fa48("1182") ? Date.now() >= slotTime + gracePeriodMs : stryMutAct_9fa48("1181") ? false : stryMutAct_9fa48("1180") ? true : (stryCov_9fa48("1180", "1181", "1182", "1183"), Date.now() > (stryMutAct_9fa48("1184") ? slotTime - gracePeriodMs : (stryCov_9fa48("1184"), slotTime + gracePeriodMs)));
  }
}

/**
 * Checks if an appointment is currently active/ongoing right now
 * (from 15 minutes before slot start up to 45 minutes after start).
 */
export function isAppointmentLive(slotAt?: string, status?: AppointmentStatus | string): boolean {
  if (stryMutAct_9fa48("1185")) {
    {}
  } else {
    stryCov_9fa48("1185");
    if (stryMutAct_9fa48("1188") ? (status === 'COMPLETED' || status === 'CANCELLED' || status === 'EXPIRED') && status === 'NO_SHOW' : stryMutAct_9fa48("1187") ? false : stryMutAct_9fa48("1186") ? true : (stryCov_9fa48("1186", "1187", "1188"), (stryMutAct_9fa48("1190") ? (status === 'COMPLETED' || status === 'CANCELLED') && status === 'EXPIRED' : stryMutAct_9fa48("1189") ? false : (stryCov_9fa48("1189", "1190"), (stryMutAct_9fa48("1192") ? status === 'COMPLETED' && status === 'CANCELLED' : stryMutAct_9fa48("1191") ? false : (stryCov_9fa48("1191", "1192"), (stryMutAct_9fa48("1194") ? status !== 'COMPLETED' : stryMutAct_9fa48("1193") ? false : (stryCov_9fa48("1193", "1194"), status === (stryMutAct_9fa48("1195") ? "" : (stryCov_9fa48("1195"), 'COMPLETED')))) || (stryMutAct_9fa48("1197") ? status !== 'CANCELLED' : stryMutAct_9fa48("1196") ? false : (stryCov_9fa48("1196", "1197"), status === (stryMutAct_9fa48("1198") ? "" : (stryCov_9fa48("1198"), 'CANCELLED')))))) || (stryMutAct_9fa48("1200") ? status !== 'EXPIRED' : stryMutAct_9fa48("1199") ? false : (stryCov_9fa48("1199", "1200"), status === (stryMutAct_9fa48("1201") ? "" : (stryCov_9fa48("1201"), 'EXPIRED')))))) || (stryMutAct_9fa48("1203") ? status !== 'NO_SHOW' : stryMutAct_9fa48("1202") ? false : (stryCov_9fa48("1202", "1203"), status === (stryMutAct_9fa48("1204") ? "" : (stryCov_9fa48("1204"), 'NO_SHOW')))))) {
      if (stryMutAct_9fa48("1205")) {
        {}
      } else {
        stryCov_9fa48("1205");
        return stryMutAct_9fa48("1206") ? true : (stryCov_9fa48("1206"), false);
      }
    }
    if (stryMutAct_9fa48("1209") ? false : stryMutAct_9fa48("1208") ? true : stryMutAct_9fa48("1207") ? slotAt : (stryCov_9fa48("1207", "1208", "1209"), !slotAt)) return stryMutAct_9fa48("1210") ? true : (stryCov_9fa48("1210"), false);
    const slotTime = new Date(slotAt).getTime();
    if (stryMutAct_9fa48("1212") ? false : stryMutAct_9fa48("1211") ? true : (stryCov_9fa48("1211", "1212"), isNaN(slotTime))) return stryMutAct_9fa48("1213") ? true : (stryCov_9fa48("1213"), false);
    const now = Date.now();
    const diffMinutes = stryMutAct_9fa48("1214") ? (slotTime - now) * 60000 : (stryCov_9fa48("1214"), (stryMutAct_9fa48("1215") ? slotTime + now : (stryCov_9fa48("1215"), slotTime - now)) / 60000);

    // Active if 15 mins before or up to 45 mins after start
    return stryMutAct_9fa48("1218") ? diffMinutes <= 15 || diffMinutes >= -45 : stryMutAct_9fa48("1217") ? false : stryMutAct_9fa48("1216") ? true : (stryCov_9fa48("1216", "1217", "1218"), (stryMutAct_9fa48("1221") ? diffMinutes > 15 : stryMutAct_9fa48("1220") ? diffMinutes < 15 : stryMutAct_9fa48("1219") ? true : (stryCov_9fa48("1219", "1220", "1221"), diffMinutes <= 15)) && (stryMutAct_9fa48("1224") ? diffMinutes < -45 : stryMutAct_9fa48("1223") ? diffMinutes > -45 : stryMutAct_9fa48("1222") ? true : (stryCov_9fa48("1222", "1223", "1224"), diffMinutes >= (stryMutAct_9fa48("1225") ? +45 : (stryCov_9fa48("1225"), -45)))));
  }
}

/**
 * Checks if an appointment is upcoming in the future (not live yet, not expired).
 */
export function isAppointmentUpcoming(slotAt?: string, status?: AppointmentStatus | string): boolean {
  if (stryMutAct_9fa48("1226")) {
    {}
  } else {
    stryCov_9fa48("1226");
    if (stryMutAct_9fa48("1229") ? (status === 'COMPLETED' || status === 'CANCELLED' || status === 'EXPIRED') && status === 'NO_SHOW' : stryMutAct_9fa48("1228") ? false : stryMutAct_9fa48("1227") ? true : (stryCov_9fa48("1227", "1228", "1229"), (stryMutAct_9fa48("1231") ? (status === 'COMPLETED' || status === 'CANCELLED') && status === 'EXPIRED' : stryMutAct_9fa48("1230") ? false : (stryCov_9fa48("1230", "1231"), (stryMutAct_9fa48("1233") ? status === 'COMPLETED' && status === 'CANCELLED' : stryMutAct_9fa48("1232") ? false : (stryCov_9fa48("1232", "1233"), (stryMutAct_9fa48("1235") ? status !== 'COMPLETED' : stryMutAct_9fa48("1234") ? false : (stryCov_9fa48("1234", "1235"), status === (stryMutAct_9fa48("1236") ? "" : (stryCov_9fa48("1236"), 'COMPLETED')))) || (stryMutAct_9fa48("1238") ? status !== 'CANCELLED' : stryMutAct_9fa48("1237") ? false : (stryCov_9fa48("1237", "1238"), status === (stryMutAct_9fa48("1239") ? "" : (stryCov_9fa48("1239"), 'CANCELLED')))))) || (stryMutAct_9fa48("1241") ? status !== 'EXPIRED' : stryMutAct_9fa48("1240") ? false : (stryCov_9fa48("1240", "1241"), status === (stryMutAct_9fa48("1242") ? "" : (stryCov_9fa48("1242"), 'EXPIRED')))))) || (stryMutAct_9fa48("1244") ? status !== 'NO_SHOW' : stryMutAct_9fa48("1243") ? false : (stryCov_9fa48("1243", "1244"), status === (stryMutAct_9fa48("1245") ? "" : (stryCov_9fa48("1245"), 'NO_SHOW')))))) {
      if (stryMutAct_9fa48("1246")) {
        {}
      } else {
        stryCov_9fa48("1246");
        return stryMutAct_9fa48("1247") ? true : (stryCov_9fa48("1247"), false);
      }
    }
    if (stryMutAct_9fa48("1250") ? false : stryMutAct_9fa48("1249") ? true : stryMutAct_9fa48("1248") ? slotAt : (stryCov_9fa48("1248", "1249", "1250"), !slotAt)) return stryMutAct_9fa48("1251") ? true : (stryCov_9fa48("1251"), false);
    const slotTime = new Date(slotAt).getTime();
    if (stryMutAct_9fa48("1253") ? false : stryMutAct_9fa48("1252") ? true : (stryCov_9fa48("1252", "1253"), isNaN(slotTime))) return stryMutAct_9fa48("1254") ? true : (stryCov_9fa48("1254"), false);
    const now = Date.now();
    const diffMinutes = stryMutAct_9fa48("1255") ? (slotTime - now) * 60000 : (stryCov_9fa48("1255"), (stryMutAct_9fa48("1256") ? slotTime + now : (stryCov_9fa48("1256"), slotTime - now)) / 60000);
    return stryMutAct_9fa48("1260") ? diffMinutes <= 15 : stryMutAct_9fa48("1259") ? diffMinutes >= 15 : stryMutAct_9fa48("1258") ? false : stryMutAct_9fa48("1257") ? true : (stryCov_9fa48("1257", "1258", "1259", "1260"), diffMinutes > 15);
  }
}

/**
 * Formats a slot timestamp into an intuitive human-readable string.
 */
export function formatAppointmentSlot(iso?: string): string {
  if (stryMutAct_9fa48("1261")) {
    {}
  } else {
    stryCov_9fa48("1261");
    if (stryMutAct_9fa48("1264") ? false : stryMutAct_9fa48("1263") ? true : stryMutAct_9fa48("1262") ? iso : (stryCov_9fa48("1262", "1263", "1264"), !iso)) return stryMutAct_9fa48("1265") ? "" : (stryCov_9fa48("1265"), 'TBA');
    const d = new Date(iso);
    if (stryMutAct_9fa48("1267") ? false : stryMutAct_9fa48("1266") ? true : (stryCov_9fa48("1266", "1267"), isNaN(d.getTime()))) return stryMutAct_9fa48("1268") ? "" : (stryCov_9fa48("1268"), 'TBA');
    const now = new Date();
    const sameDay = stryMutAct_9fa48("1271") ? d.toDateString() !== now.toDateString() : stryMutAct_9fa48("1270") ? false : stryMutAct_9fa48("1269") ? true : (stryCov_9fa48("1269", "1270", "1271"), d.toDateString() === now.toDateString());
    const tomorrow = new Date(now);
    stryMutAct_9fa48("1273") ? tomorrow.setTime(now.getDate() + 1) : (stryCov_9fa48("1273"), tomorrow.setDate(stryMutAct_9fa48("1274") ? now.getDate() - 1 : (stryCov_9fa48("1274"), now.getDate() + 1)));
    const isTomorrow = stryMutAct_9fa48("1277") ? d.toDateString() !== tomorrow.toDateString() : stryMutAct_9fa48("1276") ? false : stryMutAct_9fa48("1275") ? true : (stryCov_9fa48("1275", "1276", "1277"), d.toDateString() === tomorrow.toDateString());
    const yesterday = new Date(now);
    stryMutAct_9fa48("1279") ? yesterday.setTime(now.getDate() - 1) : (stryCov_9fa48("1279"), yesterday.setDate(stryMutAct_9fa48("1280") ? now.getDate() + 1 : (stryCov_9fa48("1280"), now.getDate() - 1)));
    const isYesterday = stryMutAct_9fa48("1283") ? d.toDateString() !== yesterday.toDateString() : stryMutAct_9fa48("1282") ? false : stryMutAct_9fa48("1281") ? true : (stryCov_9fa48("1281", "1282", "1283"), d.toDateString() === yesterday.toDateString());
    const time = d.toLocaleTimeString(stryMutAct_9fa48("1284") ? ["Stryker was here"] : (stryCov_9fa48("1284"), []), stryMutAct_9fa48("1285") ? {} : (stryCov_9fa48("1285"), {
      hour: stryMutAct_9fa48("1286") ? "" : (stryCov_9fa48("1286"), '2-digit'),
      minute: stryMutAct_9fa48("1287") ? "" : (stryCov_9fa48("1287"), '2-digit')
    }));
    if (stryMutAct_9fa48("1289") ? false : stryMutAct_9fa48("1288") ? true : (stryCov_9fa48("1288", "1289"), sameDay)) return stryMutAct_9fa48("1290") ? `` : (stryCov_9fa48("1290"), `Today · ${time}`);
    if (stryMutAct_9fa48("1292") ? false : stryMutAct_9fa48("1291") ? true : (stryCov_9fa48("1291", "1292"), isTomorrow)) return stryMutAct_9fa48("1293") ? `` : (stryCov_9fa48("1293"), `Tomorrow · ${time}`);
    if (stryMutAct_9fa48("1295") ? false : stryMutAct_9fa48("1294") ? true : (stryCov_9fa48("1294", "1295"), isYesterday)) return stryMutAct_9fa48("1296") ? `` : (stryCov_9fa48("1296"), `Yesterday · ${time}`);
    return stryMutAct_9fa48("1297") ? `` : (stryCov_9fa48("1297"), `${d.toLocaleDateString(undefined, stryMutAct_9fa48("1298") ? {} : (stryCov_9fa48("1298"), {
      weekday: stryMutAct_9fa48("1299") ? "" : (stryCov_9fa48("1299"), 'short'),
      month: stryMutAct_9fa48("1300") ? "" : (stryCov_9fa48("1300"), 'short'),
      day: stryMutAct_9fa48("1301") ? "" : (stryCov_9fa48("1301"), 'numeric')
    }))} · ${time}`);
  }
}

/**
 * Formats countdown or elapsed time relative to now.
 */
export function formatTimeRelative(iso?: string): string {
  if (stryMutAct_9fa48("1302")) {
    {}
  } else {
    stryCov_9fa48("1302");
    if (stryMutAct_9fa48("1305") ? false : stryMutAct_9fa48("1304") ? true : stryMutAct_9fa48("1303") ? iso : (stryCov_9fa48("1303", "1304", "1305"), !iso)) return stryMutAct_9fa48("1306") ? "Stryker was here!" : (stryCov_9fa48("1306"), '');
    const diffMs = stryMutAct_9fa48("1307") ? new Date(iso).getTime() + Date.now() : (stryCov_9fa48("1307"), new Date(iso).getTime() - Date.now());
    const mins = Math.round(stryMutAct_9fa48("1308") ? diffMs * 60000 : (stryCov_9fa48("1308"), diffMs / 60000));
    if (stryMutAct_9fa48("1311") ? mins > 0 || mins <= 15 : stryMutAct_9fa48("1310") ? false : stryMutAct_9fa48("1309") ? true : (stryCov_9fa48("1309", "1310", "1311"), (stryMutAct_9fa48("1314") ? mins <= 0 : stryMutAct_9fa48("1313") ? mins >= 0 : stryMutAct_9fa48("1312") ? true : (stryCov_9fa48("1312", "1313", "1314"), mins > 0)) && (stryMutAct_9fa48("1317") ? mins > 15 : stryMutAct_9fa48("1316") ? mins < 15 : stryMutAct_9fa48("1315") ? true : (stryCov_9fa48("1315", "1316", "1317"), mins <= 15)))) return stryMutAct_9fa48("1318") ? `` : (stryCov_9fa48("1318"), `in ${mins} min`);
    if (stryMutAct_9fa48("1321") ? mins <= 0 || mins >= -45 : stryMutAct_9fa48("1320") ? false : stryMutAct_9fa48("1319") ? true : (stryCov_9fa48("1319", "1320", "1321"), (stryMutAct_9fa48("1324") ? mins > 0 : stryMutAct_9fa48("1323") ? mins < 0 : stryMutAct_9fa48("1322") ? true : (stryCov_9fa48("1322", "1323", "1324"), mins <= 0)) && (stryMutAct_9fa48("1327") ? mins < -45 : stryMutAct_9fa48("1326") ? mins > -45 : stryMutAct_9fa48("1325") ? true : (stryCov_9fa48("1325", "1326", "1327"), mins >= (stryMutAct_9fa48("1328") ? +45 : (stryCov_9fa48("1328"), -45)))))) return stryMutAct_9fa48("1329") ? "" : (stryCov_9fa48("1329"), 'Live now · in session');
    if (stryMutAct_9fa48("1333") ? mins >= -45 : stryMutAct_9fa48("1332") ? mins <= -45 : stryMutAct_9fa48("1331") ? false : stryMutAct_9fa48("1330") ? true : (stryCov_9fa48("1330", "1331", "1332", "1333"), mins < (stryMutAct_9fa48("1334") ? +45 : (stryCov_9fa48("1334"), -45)))) {
      if (stryMutAct_9fa48("1335")) {
        {}
      } else {
        stryCov_9fa48("1335");
        const elapsedDays = Math.abs(Math.round(stryMutAct_9fa48("1336") ? mins * (60 * 24) : (stryCov_9fa48("1336"), mins / (stryMutAct_9fa48("1337") ? 60 / 24 : (stryCov_9fa48("1337"), 60 * 24)))));
        if (stryMutAct_9fa48("1340") ? elapsedDays !== 0 : stryMutAct_9fa48("1339") ? false : stryMutAct_9fa48("1338") ? true : (stryCov_9fa48("1338", "1339", "1340"), elapsedDays === 0)) return stryMutAct_9fa48("1341") ? "" : (stryCov_9fa48("1341"), 'Missed earlier today');
        return stryMutAct_9fa48("1342") ? `` : (stryCov_9fa48("1342"), `Missed ${elapsedDays} day${(stryMutAct_9fa48("1345") ? elapsedDays !== 1 : stryMutAct_9fa48("1344") ? false : stryMutAct_9fa48("1343") ? true : (stryCov_9fa48("1343", "1344", "1345"), elapsedDays === 1)) ? stryMutAct_9fa48("1346") ? "Stryker was here!" : (stryCov_9fa48("1346"), '') : stryMutAct_9fa48("1347") ? "" : (stryCov_9fa48("1347"), 's')} ago`);
      }
    }
    const hours = Math.round(stryMutAct_9fa48("1348") ? mins * 60 : (stryCov_9fa48("1348"), mins / 60));
    if (stryMutAct_9fa48("1352") ? hours >= 24 : stryMutAct_9fa48("1351") ? hours <= 24 : stryMutAct_9fa48("1350") ? false : stryMutAct_9fa48("1349") ? true : (stryCov_9fa48("1349", "1350", "1351", "1352"), hours < 24)) return stryMutAct_9fa48("1353") ? `` : (stryCov_9fa48("1353"), `in ${hours} h`);
    const days = Math.round(stryMutAct_9fa48("1354") ? hours * 24 : (stryCov_9fa48("1354"), hours / 24));
    return stryMutAct_9fa48("1355") ? `` : (stryCov_9fa48("1355"), `in ${days} day${(stryMutAct_9fa48("1358") ? days !== 1 : stryMutAct_9fa48("1357") ? false : stryMutAct_9fa48("1356") ? true : (stryCov_9fa48("1356", "1357", "1358"), days === 1)) ? stryMutAct_9fa48("1359") ? "Stryker was here!" : (stryCov_9fa48("1359"), '') : stryMutAct_9fa48("1360") ? "" : (stryCov_9fa48("1360"), 's')}`);
  }
}

/**
 * Returns comprehensive status metadata and UI styling for an appointment.
 */
export function getAppointmentStatusDetails(appt: {
  slotAt?: string;
  status?: AppointmentStatus | string;
}): EffectiveStatusDetails {
  if (stryMutAct_9fa48("1361")) {
    {}
  } else {
    stryCov_9fa48("1361");
    const {
      slotAt,
      status
    } = appt;

    // 1. Explicit Cancelled
    if (stryMutAct_9fa48("1364") ? status !== 'CANCELLED' : stryMutAct_9fa48("1363") ? false : stryMutAct_9fa48("1362") ? true : (stryCov_9fa48("1362", "1363", "1364"), status === (stryMutAct_9fa48("1365") ? "" : (stryCov_9fa48("1365"), 'CANCELLED')))) {
      if (stryMutAct_9fa48("1366")) {
        {}
      } else {
        stryCov_9fa48("1366");
        return stryMutAct_9fa48("1367") ? {} : (stryCov_9fa48("1367"), {
          key: stryMutAct_9fa48("1368") ? "" : (stryCov_9fa48("1368"), 'CANCELLED'),
          label: stryMutAct_9fa48("1369") ? "" : (stryCov_9fa48("1369"), 'Cancelled'),
          badgeColor: stryMutAct_9fa48("1370") ? "" : (stryCov_9fa48("1370"), '#dc2626'),
          badgeBg: stryMutAct_9fa48("1371") ? "" : (stryCov_9fa48("1371"), '#fef2f2'),
          badgeBorder: stryMutAct_9fa48("1372") ? "" : (stryCov_9fa48("1372"), '#fecaca'),
          timeContext: stryMutAct_9fa48("1373") ? "" : (stryCov_9fa48("1373"), 'Appointment cancelled'),
          canJoinCall: stryMutAct_9fa48("1374") ? true : (stryCov_9fa48("1374"), false),
          canCancel: stryMutAct_9fa48("1375") ? true : (stryCov_9fa48("1375"), false),
          isPast: stryMutAct_9fa48("1376") ? false : (stryCov_9fa48("1376"), true),
          description: stryMutAct_9fa48("1377") ? "" : (stryCov_9fa48("1377"), 'Consultation was cancelled. Slot was released.')
        });
      }
    }

    // 2. Explicit Completed
    if (stryMutAct_9fa48("1380") ? status !== 'COMPLETED' : stryMutAct_9fa48("1379") ? false : stryMutAct_9fa48("1378") ? true : (stryCov_9fa48("1378", "1379", "1380"), status === (stryMutAct_9fa48("1381") ? "" : (stryCov_9fa48("1381"), 'COMPLETED')))) {
      if (stryMutAct_9fa48("1382")) {
        {}
      } else {
        stryCov_9fa48("1382");
        return stryMutAct_9fa48("1383") ? {} : (stryCov_9fa48("1383"), {
          key: stryMutAct_9fa48("1384") ? "" : (stryCov_9fa48("1384"), 'COMPLETED'),
          label: stryMutAct_9fa48("1385") ? "" : (stryCov_9fa48("1385"), 'Completed'),
          badgeColor: stryMutAct_9fa48("1386") ? "" : (stryCov_9fa48("1386"), '#059669'),
          badgeBg: stryMutAct_9fa48("1387") ? "" : (stryCov_9fa48("1387"), '#ecfdf5'),
          badgeBorder: stryMutAct_9fa48("1388") ? "" : (stryCov_9fa48("1388"), '#a7f3d0'),
          timeContext: stryMutAct_9fa48("1389") ? "" : (stryCov_9fa48("1389"), 'Consultation completed'),
          canJoinCall: stryMutAct_9fa48("1390") ? true : (stryCov_9fa48("1390"), false),
          canCancel: stryMutAct_9fa48("1391") ? true : (stryCov_9fa48("1391"), false),
          isPast: stryMutAct_9fa48("1392") ? false : (stryCov_9fa48("1392"), true),
          description: stryMutAct_9fa48("1393") ? "" : (stryCov_9fa48("1393"), 'Consultation finished successfully. Clinical records and meeting summary available.')
        });
      }
    }

    // 3. Explicit No-show
    if (stryMutAct_9fa48("1396") ? status !== 'NO_SHOW' : stryMutAct_9fa48("1395") ? false : stryMutAct_9fa48("1394") ? true : (stryCov_9fa48("1394", "1395", "1396"), status === (stryMutAct_9fa48("1397") ? "" : (stryCov_9fa48("1397"), 'NO_SHOW')))) {
      if (stryMutAct_9fa48("1398")) {
        {}
      } else {
        stryCov_9fa48("1398");
        return stryMutAct_9fa48("1399") ? {} : (stryCov_9fa48("1399"), {
          key: stryMutAct_9fa48("1400") ? "" : (stryCov_9fa48("1400"), 'NO_SHOW'),
          label: stryMutAct_9fa48("1401") ? "" : (stryCov_9fa48("1401"), 'Missed (No-show)'),
          badgeColor: stryMutAct_9fa48("1402") ? "" : (stryCov_9fa48("1402"), '#d97706'),
          badgeBg: stryMutAct_9fa48("1403") ? "" : (stryCov_9fa48("1403"), '#fffbeb'),
          badgeBorder: stryMutAct_9fa48("1404") ? "" : (stryCov_9fa48("1404"), '#fde68a'),
          timeContext: stryMutAct_9fa48("1405") ? "" : (stryCov_9fa48("1405"), 'Patient did not attend'),
          canJoinCall: stryMutAct_9fa48("1406") ? true : (stryCov_9fa48("1406"), false),
          canCancel: stryMutAct_9fa48("1407") ? true : (stryCov_9fa48("1407"), false),
          isPast: stryMutAct_9fa48("1408") ? false : (stryCov_9fa48("1408"), true),
          description: stryMutAct_9fa48("1409") ? "" : (stryCov_9fa48("1409"), 'Clinician marked as no-show. The consultation window has closed.')
        });
      }
    }

    // 4. Elapsed Slot -> Expired / Missed
    if (stryMutAct_9fa48("1411") ? false : stryMutAct_9fa48("1410") ? true : (stryCov_9fa48("1410", "1411"), isAppointmentExpired(slotAt, status))) {
      if (stryMutAct_9fa48("1412")) {
        {}
      } else {
        stryCov_9fa48("1412");
        return stryMutAct_9fa48("1413") ? {} : (stryCov_9fa48("1413"), {
          key: stryMutAct_9fa48("1414") ? "" : (stryCov_9fa48("1414"), 'EXPIRED'),
          label: stryMutAct_9fa48("1415") ? "" : (stryCov_9fa48("1415"), 'Missed / Expired'),
          badgeColor: stryMutAct_9fa48("1416") ? "" : (stryCov_9fa48("1416"), '#b91c1c'),
          badgeBg: stryMutAct_9fa48("1417") ? "" : (stryCov_9fa48("1417"), '#fef2f2'),
          badgeBorder: stryMutAct_9fa48("1418") ? "" : (stryCov_9fa48("1418"), '#fecaca'),
          timeContext: formatTimeRelative(slotAt),
          canJoinCall: stryMutAct_9fa48("1419") ? true : (stryCov_9fa48("1419"), false),
          canCancel: stryMutAct_9fa48("1420") ? true : (stryCov_9fa48("1420"), false),
          isPast: stryMutAct_9fa48("1421") ? false : (stryCov_9fa48("1421"), true),
          description: stryMutAct_9fa48("1422") ? "" : (stryCov_9fa48("1422"), 'The scheduled consultation time has passed without attendance. The room is closed.')
        });
      }
    }

    // 5. Active Live Session
    if (stryMutAct_9fa48("1424") ? false : stryMutAct_9fa48("1423") ? true : (stryCov_9fa48("1423", "1424"), isAppointmentLive(slotAt, status))) {
      if (stryMutAct_9fa48("1425")) {
        {}
      } else {
        stryCov_9fa48("1425");
        return stryMutAct_9fa48("1426") ? {} : (stryCov_9fa48("1426"), {
          key: stryMutAct_9fa48("1427") ? "" : (stryCov_9fa48("1427"), 'LIVE_NOW'),
          label: stryMutAct_9fa48("1428") ? "" : (stryCov_9fa48("1428"), 'Live now'),
          badgeColor: stryMutAct_9fa48("1429") ? "" : (stryCov_9fa48("1429"), '#059669'),
          badgeBg: stryMutAct_9fa48("1430") ? "" : (stryCov_9fa48("1430"), '#ecfdf5'),
          badgeBorder: stryMutAct_9fa48("1431") ? "" : (stryCov_9fa48("1431"), '#a7f3d0'),
          timeContext: stryMutAct_9fa48("1432") ? "" : (stryCov_9fa48("1432"), 'Consultation window open'),
          canJoinCall: stryMutAct_9fa48("1433") ? false : (stryCov_9fa48("1433"), true),
          canCancel: stryMutAct_9fa48("1434") ? true : (stryCov_9fa48("1434"), false),
          isPast: stryMutAct_9fa48("1435") ? true : (stryCov_9fa48("1435"), false),
          description: stryMutAct_9fa48("1436") ? "" : (stryCov_9fa48("1436"), 'Your physician is available or in session. Click to enter the video room.')
        });
      }
    }

    // 6. Future Upcoming
    return stryMutAct_9fa48("1437") ? {} : (stryCov_9fa48("1437"), {
      key: stryMutAct_9fa48("1438") ? "" : (stryCov_9fa48("1438"), 'UPCOMING'),
      label: (stryMutAct_9fa48("1441") ? status !== 'CONFIRMED' : stryMutAct_9fa48("1440") ? false : stryMutAct_9fa48("1439") ? true : (stryCov_9fa48("1439", "1440", "1441"), status === (stryMutAct_9fa48("1442") ? "" : (stryCov_9fa48("1442"), 'CONFIRMED')))) ? stryMutAct_9fa48("1443") ? "" : (stryCov_9fa48("1443"), 'Confirmed') : stryMutAct_9fa48("1444") ? "" : (stryCov_9fa48("1444"), 'Booked'),
      badgeColor: stryMutAct_9fa48("1445") ? "" : (stryCov_9fa48("1445"), '#0f766e'),
      badgeBg: stryMutAct_9fa48("1446") ? "" : (stryCov_9fa48("1446"), '#eaf6f2'),
      badgeBorder: stryMutAct_9fa48("1447") ? "" : (stryCov_9fa48("1447"), '#d9ece7'),
      timeContext: formatTimeRelative(slotAt),
      canJoinCall: stryMutAct_9fa48("1448") ? true : (stryCov_9fa48("1448"), false),
      canCancel: stryMutAct_9fa48("1449") ? false : (stryCov_9fa48("1449"), true),
      isPast: stryMutAct_9fa48("1450") ? true : (stryCov_9fa48("1450"), false),
      description: stryMutAct_9fa48("1451") ? "" : (stryCov_9fa48("1451"), 'Scheduled on medical roster. Waiting for session start.')
    });
  }
}