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
export interface PhoneValidationResult {
  isValid: boolean;
  message: string;
}
const PHONE_REGEX = stryMutAct_9fa48("1626") ? /^(?:\+?[0-9](?:[\s\-()]{0,2}[^0-9]){6,14})?$/ : stryMutAct_9fa48("1625") ? /^(?:\+?[0-9](?:[\S\-()]{0,2}[0-9]){6,14})?$/ : stryMutAct_9fa48("1624") ? /^(?:\+?[0-9](?:[^\s\-()]{0,2}[0-9]){6,14})?$/ : stryMutAct_9fa48("1623") ? /^(?:\+?[0-9](?:[\s\-()][0-9]){6,14})?$/ : stryMutAct_9fa48("1622") ? /^(?:\+?[0-9](?:[\s\-()]{0,2}[0-9]))?$/ : stryMutAct_9fa48("1621") ? /^(?:\+?[^0-9](?:[\s\-()]{0,2}[0-9]){6,14})?$/ : stryMutAct_9fa48("1620") ? /^(?:\+[0-9](?:[\s\-()]{0,2}[0-9]){6,14})?$/ : stryMutAct_9fa48("1619") ? /^(?:\+?[0-9](?:[\s\-()]{0,2}[0-9]){6,14})$/ : stryMutAct_9fa48("1618") ? /^(?:\+?[0-9](?:[\s\-()]{0,2}[0-9]){6,14})?/ : stryMutAct_9fa48("1617") ? /(?:\+?[0-9](?:[\s\-()]{0,2}[0-9]){6,14})?$/ : (stryCov_9fa48("1617", "1618", "1619", "1620", "1621", "1622", "1623", "1624", "1625", "1626"), /^(?:\+?[0-9](?:[\s\-()]{0,2}[0-9]){6,14})?$/);
export function validatePhoneNumber(phone: string | undefined | null): PhoneValidationResult {
  if (stryMutAct_9fa48("1627")) {
    {}
  } else {
    stryCov_9fa48("1627");
    const trimmed = stryMutAct_9fa48("1628") ? phone ?? '' : (stryCov_9fa48("1628"), (stryMutAct_9fa48("1629") ? phone && '' : (stryCov_9fa48("1629"), phone ?? (stryMutAct_9fa48("1630") ? "Stryker was here!" : (stryCov_9fa48("1630"), '')))).trim());
    if (stryMutAct_9fa48("1633") ? false : stryMutAct_9fa48("1632") ? true : stryMutAct_9fa48("1631") ? trimmed : (stryCov_9fa48("1631", "1632", "1633"), !trimmed)) {
      if (stryMutAct_9fa48("1634")) {
        {}
      } else {
        stryCov_9fa48("1634");
        return stryMutAct_9fa48("1635") ? {} : (stryCov_9fa48("1635"), {
          isValid: stryMutAct_9fa48("1636") ? false : (stryCov_9fa48("1636"), true),
          message: stryMutAct_9fa48("1637") ? "Stryker was here!" : (stryCov_9fa48("1637"), '')
        });
      }
    }
    if (stryMutAct_9fa48("1640") ? false : stryMutAct_9fa48("1639") ? true : stryMutAct_9fa48("1638") ? PHONE_REGEX.test(trimmed) : (stryCov_9fa48("1638", "1639", "1640"), !PHONE_REGEX.test(trimmed))) {
      if (stryMutAct_9fa48("1641")) {
        {}
      } else {
        stryCov_9fa48("1641");
        return stryMutAct_9fa48("1642") ? {} : (stryCov_9fa48("1642"), {
          isValid: stryMutAct_9fa48("1643") ? true : (stryCov_9fa48("1643"), false),
          message: stryMutAct_9fa48("1644") ? "" : (stryCov_9fa48("1644"), 'Please enter a valid phone number (7–15 digits, optional + prefix)')
        });
      }
    }
    return stryMutAct_9fa48("1645") ? {} : (stryCov_9fa48("1645"), {
      isValid: stryMutAct_9fa48("1646") ? false : (stryCov_9fa48("1646"), true),
      message: stryMutAct_9fa48("1647") ? "Stryker was here!" : (stryCov_9fa48("1647"), '')
    });
  }
}