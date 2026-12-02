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
export interface PasswordValidationResult {
  isValid: boolean;
  message: string;
}
export interface PasswordRequirement {
  id: 'length' | 'uppercase' | 'lowercase' | 'number' | 'special';
  label: string;
  met: boolean;
}
export type PasswordStrengthLevel = 'empty' | 'weak' | 'fair' | 'good' | 'strong';
export interface PasswordStrengthInfo {
  score: number;
  maxScore: number;
  level: PasswordStrengthLevel;
  label: string;
  requirements: PasswordRequirement[];
}
export function getPasswordStrength(password: string): PasswordStrengthInfo {
  if (stryMutAct_9fa48("1452")) {
    {}
  } else {
    stryCov_9fa48("1452");
    const requirements: PasswordRequirement[] = stryMutAct_9fa48("1453") ? [] : (stryCov_9fa48("1453"), [stryMutAct_9fa48("1454") ? {} : (stryCov_9fa48("1454"), {
      id: stryMutAct_9fa48("1455") ? "" : (stryCov_9fa48("1455"), 'length'),
      label: stryMutAct_9fa48("1456") ? "" : (stryCov_9fa48("1456"), '8+ characters'),
      met: stryMutAct_9fa48("1460") ? password.length < 8 : stryMutAct_9fa48("1459") ? password.length > 8 : stryMutAct_9fa48("1458") ? false : stryMutAct_9fa48("1457") ? true : (stryCov_9fa48("1457", "1458", "1459", "1460"), password.length >= 8)
    }), stryMutAct_9fa48("1461") ? {} : (stryCov_9fa48("1461"), {
      id: stryMutAct_9fa48("1462") ? "" : (stryCov_9fa48("1462"), 'uppercase'),
      label: stryMutAct_9fa48("1463") ? "" : (stryCov_9fa48("1463"), 'Uppercase (A-Z)'),
      met: (stryMutAct_9fa48("1464") ? /[^A-Z]/ : (stryCov_9fa48("1464"), /[A-Z]/)).test(password)
    }), stryMutAct_9fa48("1465") ? {} : (stryCov_9fa48("1465"), {
      id: stryMutAct_9fa48("1466") ? "" : (stryCov_9fa48("1466"), 'lowercase'),
      label: stryMutAct_9fa48("1467") ? "" : (stryCov_9fa48("1467"), 'Lowercase (a-z)'),
      met: (stryMutAct_9fa48("1468") ? /[^a-z]/ : (stryCov_9fa48("1468"), /[a-z]/)).test(password)
    }), stryMutAct_9fa48("1469") ? {} : (stryCov_9fa48("1469"), {
      id: stryMutAct_9fa48("1470") ? "" : (stryCov_9fa48("1470"), 'number'),
      label: stryMutAct_9fa48("1471") ? "" : (stryCov_9fa48("1471"), 'Number (0-9)'),
      met: (stryMutAct_9fa48("1472") ? /[^0-9]/ : (stryCov_9fa48("1472"), /[0-9]/)).test(password)
    }), stryMutAct_9fa48("1473") ? {} : (stryCov_9fa48("1473"), {
      id: stryMutAct_9fa48("1474") ? "" : (stryCov_9fa48("1474"), 'special'),
      label: stryMutAct_9fa48("1475") ? "" : (stryCov_9fa48("1475"), 'Symbol (!@#$...)'),
      met: (stryMutAct_9fa48("1476") ? /[A-Za-z0-9]/ : (stryCov_9fa48("1476"), /[^A-Za-z0-9]/)).test(password)
    })]);
    const score = stryMutAct_9fa48("1477") ? requirements.length : (stryCov_9fa48("1477"), requirements.filter(stryMutAct_9fa48("1478") ? () => undefined : (stryCov_9fa48("1478"), r => r.met)).length);
    const maxScore = requirements.length;
    let level: PasswordStrengthLevel = stryMutAct_9fa48("1479") ? "" : (stryCov_9fa48("1479"), 'empty');
    let label = stryMutAct_9fa48("1480") ? "Stryker was here!" : (stryCov_9fa48("1480"), '');
    if (stryMutAct_9fa48("1484") ? password.length <= 0 : stryMutAct_9fa48("1483") ? password.length >= 0 : stryMutAct_9fa48("1482") ? false : stryMutAct_9fa48("1481") ? true : (stryCov_9fa48("1481", "1482", "1483", "1484"), password.length > 0)) {
      if (stryMutAct_9fa48("1485")) {
        {}
      } else {
        stryCov_9fa48("1485");
        if (stryMutAct_9fa48("1489") ? score > 2 : stryMutAct_9fa48("1488") ? score < 2 : stryMutAct_9fa48("1487") ? false : stryMutAct_9fa48("1486") ? true : (stryCov_9fa48("1486", "1487", "1488", "1489"), score <= 2)) {
          if (stryMutAct_9fa48("1490")) {
            {}
          } else {
            stryCov_9fa48("1490");
            level = stryMutAct_9fa48("1491") ? "" : (stryCov_9fa48("1491"), 'weak');
            label = stryMutAct_9fa48("1492") ? "" : (stryCov_9fa48("1492"), 'Weak');
          }
        } else if (stryMutAct_9fa48("1495") ? score !== 3 : stryMutAct_9fa48("1494") ? false : stryMutAct_9fa48("1493") ? true : (stryCov_9fa48("1493", "1494", "1495"), score === 3)) {
          if (stryMutAct_9fa48("1496")) {
            {}
          } else {
            stryCov_9fa48("1496");
            level = stryMutAct_9fa48("1497") ? "" : (stryCov_9fa48("1497"), 'fair');
            label = stryMutAct_9fa48("1498") ? "" : (stryCov_9fa48("1498"), 'Fair');
          }
        } else if (stryMutAct_9fa48("1501") ? score !== 4 : stryMutAct_9fa48("1500") ? false : stryMutAct_9fa48("1499") ? true : (stryCov_9fa48("1499", "1500", "1501"), score === 4)) {
          if (stryMutAct_9fa48("1502")) {
            {}
          } else {
            stryCov_9fa48("1502");
            level = stryMutAct_9fa48("1503") ? "" : (stryCov_9fa48("1503"), 'good');
            label = stryMutAct_9fa48("1504") ? "" : (stryCov_9fa48("1504"), 'Good');
          }
        } else {
          if (stryMutAct_9fa48("1505")) {
            {}
          } else {
            stryCov_9fa48("1505");
            level = stryMutAct_9fa48("1506") ? "" : (stryCov_9fa48("1506"), 'strong');
            label = stryMutAct_9fa48("1507") ? "" : (stryCov_9fa48("1507"), 'Strong');
          }
        }
      }
    }
    return stryMutAct_9fa48("1508") ? {} : (stryCov_9fa48("1508"), {
      score,
      maxScore,
      level,
      label,
      requirements
    });
  }
}
export function validateStrongPassword(password: string): PasswordValidationResult {
  if (stryMutAct_9fa48("1509")) {
    {}
  } else {
    stryCov_9fa48("1509");
    if (stryMutAct_9fa48("1512") ? false : stryMutAct_9fa48("1511") ? true : stryMutAct_9fa48("1510") ? password : (stryCov_9fa48("1510", "1511", "1512"), !password)) {
      if (stryMutAct_9fa48("1513")) {
        {}
      } else {
        stryCov_9fa48("1513");
        return stryMutAct_9fa48("1514") ? {} : (stryCov_9fa48("1514"), {
          isValid: stryMutAct_9fa48("1515") ? true : (stryCov_9fa48("1515"), false),
          message: stryMutAct_9fa48("1516") ? "" : (stryCov_9fa48("1516"), 'Password is required')
        });
      }
    }
    if (stryMutAct_9fa48("1520") ? password.length >= 8 : stryMutAct_9fa48("1519") ? password.length <= 8 : stryMutAct_9fa48("1518") ? false : stryMutAct_9fa48("1517") ? true : (stryCov_9fa48("1517", "1518", "1519", "1520"), password.length < 8)) {
      if (stryMutAct_9fa48("1521")) {
        {}
      } else {
        stryCov_9fa48("1521");
        return stryMutAct_9fa48("1522") ? {} : (stryCov_9fa48("1522"), {
          isValid: stryMutAct_9fa48("1523") ? true : (stryCov_9fa48("1523"), false),
          message: stryMutAct_9fa48("1524") ? "" : (stryCov_9fa48("1524"), 'Password must be at least 8 characters long')
        });
      }
    }
    if (stryMutAct_9fa48("1527") ? false : stryMutAct_9fa48("1526") ? true : stryMutAct_9fa48("1525") ? /[A-Z]/.test(password) : (stryCov_9fa48("1525", "1526", "1527"), !(stryMutAct_9fa48("1528") ? /[^A-Z]/ : (stryCov_9fa48("1528"), /[A-Z]/)).test(password))) {
      if (stryMutAct_9fa48("1529")) {
        {}
      } else {
        stryCov_9fa48("1529");
        return stryMutAct_9fa48("1530") ? {} : (stryCov_9fa48("1530"), {
          isValid: stryMutAct_9fa48("1531") ? true : (stryCov_9fa48("1531"), false),
          message: stryMutAct_9fa48("1532") ? "" : (stryCov_9fa48("1532"), 'Password must contain at least one uppercase letter')
        });
      }
    }
    if (stryMutAct_9fa48("1535") ? false : stryMutAct_9fa48("1534") ? true : stryMutAct_9fa48("1533") ? /[a-z]/.test(password) : (stryCov_9fa48("1533", "1534", "1535"), !(stryMutAct_9fa48("1536") ? /[^a-z]/ : (stryCov_9fa48("1536"), /[a-z]/)).test(password))) {
      if (stryMutAct_9fa48("1537")) {
        {}
      } else {
        stryCov_9fa48("1537");
        return stryMutAct_9fa48("1538") ? {} : (stryCov_9fa48("1538"), {
          isValid: stryMutAct_9fa48("1539") ? true : (stryCov_9fa48("1539"), false),
          message: stryMutAct_9fa48("1540") ? "" : (stryCov_9fa48("1540"), 'Password must contain at least one lowercase letter')
        });
      }
    }
    if (stryMutAct_9fa48("1543") ? false : stryMutAct_9fa48("1542") ? true : stryMutAct_9fa48("1541") ? /[0-9]/.test(password) : (stryCov_9fa48("1541", "1542", "1543"), !(stryMutAct_9fa48("1544") ? /[^0-9]/ : (stryCov_9fa48("1544"), /[0-9]/)).test(password))) {
      if (stryMutAct_9fa48("1545")) {
        {}
      } else {
        stryCov_9fa48("1545");
        return stryMutAct_9fa48("1546") ? {} : (stryCov_9fa48("1546"), {
          isValid: stryMutAct_9fa48("1547") ? true : (stryCov_9fa48("1547"), false),
          message: stryMutAct_9fa48("1548") ? "" : (stryCov_9fa48("1548"), 'Password must contain at least one number')
        });
      }
    }
    if (stryMutAct_9fa48("1551") ? false : stryMutAct_9fa48("1550") ? true : stryMutAct_9fa48("1549") ? /[^A-Za-z0-9]/.test(password) : (stryCov_9fa48("1549", "1550", "1551"), !(stryMutAct_9fa48("1552") ? /[A-Za-z0-9]/ : (stryCov_9fa48("1552"), /[^A-Za-z0-9]/)).test(password))) {
      if (stryMutAct_9fa48("1553")) {
        {}
      } else {
        stryCov_9fa48("1553");
        return stryMutAct_9fa48("1554") ? {} : (stryCov_9fa48("1554"), {
          isValid: stryMutAct_9fa48("1555") ? true : (stryCov_9fa48("1555"), false),
          message: stryMutAct_9fa48("1556") ? "" : (stryCov_9fa48("1556"), 'Password must contain at least one special character')
        });
      }
    }
    return stryMutAct_9fa48("1557") ? {} : (stryCov_9fa48("1557"), {
      isValid: stryMutAct_9fa48("1558") ? false : (stryCov_9fa48("1558"), true),
      message: stryMutAct_9fa48("1559") ? "Stryker was here!" : (stryCov_9fa48("1559"), '')
    });
  }
}