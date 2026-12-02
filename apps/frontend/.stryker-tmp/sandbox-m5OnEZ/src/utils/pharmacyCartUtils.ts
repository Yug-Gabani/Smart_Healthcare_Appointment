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
import { pharmacyCommerceApi } from '../services/api.ts';
import type { Prescription } from '../types';

/**
 * Reusable utility to add all prescribed medicines in a prescription to the patient's active cart.
 * Searches the pharmacy catalogue by drug name, checks stock, and adds 1 unit per medicine.
 * Returns an array of warning strings for any items out of stock or not found.
 */
export async function addPrescriptionToCart(rx: Prescription): Promise<string[]> {
  if (stryMutAct_9fa48("1560")) {
    {}
  } else {
    stryCov_9fa48("1560");
    const warnings: string[] = stryMutAct_9fa48("1561") ? ["Stryker was here"] : (stryCov_9fa48("1561"), []);
    if (stryMutAct_9fa48("1564") ? !rx.items && rx.items.length === 0 : stryMutAct_9fa48("1563") ? false : stryMutAct_9fa48("1562") ? true : (stryCov_9fa48("1562", "1563", "1564"), (stryMutAct_9fa48("1565") ? rx.items : (stryCov_9fa48("1565"), !rx.items)) || (stryMutAct_9fa48("1567") ? rx.items.length !== 0 : stryMutAct_9fa48("1566") ? false : (stryCov_9fa48("1566", "1567"), rx.items.length === 0)))) {
      if (stryMutAct_9fa48("1568")) {
        {}
      } else {
        stryCov_9fa48("1568");
        return stryMutAct_9fa48("1569") ? [] : (stryCov_9fa48("1569"), [stryMutAct_9fa48("1570") ? "" : (stryCov_9fa48("1570"), 'This prescription does not contain any medications.')]);
      }
    }
    for (const item of rx.items) {
      if (stryMutAct_9fa48("1571")) {
        {}
      } else {
        stryCov_9fa48("1571");
        try {
          if (stryMutAct_9fa48("1572")) {
            {}
          } else {
            stryCov_9fa48("1572");
            // Search catalogue by drug name (case-insensitive, partial match via backend ILIKE)
            const result = await pharmacyCommerceApi.getMedicines(stryMutAct_9fa48("1573") ? {} : (stryCov_9fa48("1573"), {
              search: item.drugName,
              size: 5
            }));

            // Pick best match (exact name match first, or first result)
            const match = stryMutAct_9fa48("1574") ? result.content.find(m => m.name.toLowerCase() === item.drugName.toLowerCase()) && result.content[0] : (stryCov_9fa48("1574"), result.content.find(stryMutAct_9fa48("1575") ? () => undefined : (stryCov_9fa48("1575"), m => stryMutAct_9fa48("1578") ? m.name.toLowerCase() !== item.drugName.toLowerCase() : stryMutAct_9fa48("1577") ? false : stryMutAct_9fa48("1576") ? true : (stryCov_9fa48("1576", "1577", "1578"), (stryMutAct_9fa48("1579") ? m.name.toUpperCase() : (stryCov_9fa48("1579"), m.name.toLowerCase())) === (stryMutAct_9fa48("1580") ? item.drugName.toUpperCase() : (stryCov_9fa48("1580"), item.drugName.toLowerCase()))))) ?? result.content[0]);
            if (stryMutAct_9fa48("1583") ? false : stryMutAct_9fa48("1582") ? true : stryMutAct_9fa48("1581") ? match : (stryCov_9fa48("1581", "1582", "1583"), !match)) {
              if (stryMutAct_9fa48("1584")) {
                {}
              } else {
                stryCov_9fa48("1584");
                warnings.push(stryMutAct_9fa48("1586") ? `` : (stryCov_9fa48("1586"), `"${item.drugName}" — not found in pharmacy catalogue`));
                continue;
              }
            }
            if (stryMutAct_9fa48("1590") ? match.stockQuantity >= 1 : stryMutAct_9fa48("1589") ? match.stockQuantity <= 1 : stryMutAct_9fa48("1588") ? false : stryMutAct_9fa48("1587") ? true : (stryCov_9fa48("1587", "1588", "1589", "1590"), match.stockQuantity < 1)) {
              if (stryMutAct_9fa48("1591")) {
                {}
              } else {
                stryCov_9fa48("1591");
                warnings.push(stryMutAct_9fa48("1593") ? `` : (stryCov_9fa48("1593"), `"${match.name}" — currently out of stock`));
                continue;
              }
            }

            // Add 1 unit per prescribed drug
            await pharmacyCommerceApi.addToCart(match.id, 1);
          }
        } catch (err: any) {
          if (stryMutAct_9fa48("1594")) {
            {}
          } else {
            stryCov_9fa48("1594");
            warnings.push(stryMutAct_9fa48("1596") ? `` : (stryCov_9fa48("1596"), `"${item.drugName}" — could not be added (${stryMutAct_9fa48("1597") ? err?.message && 'unknown error' : (stryCov_9fa48("1597"), (stryMutAct_9fa48("1598") ? err.message : (stryCov_9fa48("1598"), err?.message)) ?? (stryMutAct_9fa48("1599") ? "" : (stryCov_9fa48("1599"), 'unknown error')))})`));
          }
        }
      }
    }
    return warnings;
  }
}

/**
 * 1-Click PDF downloader supporting desktop and mobile browsers.
 * Fetches the PDF with Authorization header, creates an object URL, and triggers download.
 */
export async function downloadPdfBlob(url: string, filename: string): Promise<void> {
  if (stryMutAct_9fa48("1600")) {
    {}
  } else {
    stryCov_9fa48("1600");
    const token = localStorage.getItem(stryMutAct_9fa48("1601") ? "" : (stryCov_9fa48("1601"), 'pulsecare_token'));
    const res = await fetch(url, stryMutAct_9fa48("1602") ? {} : (stryCov_9fa48("1602"), {
      headers: token ? stryMutAct_9fa48("1603") ? {} : (stryCov_9fa48("1603"), {
        Authorization: stryMutAct_9fa48("1604") ? `` : (stryCov_9fa48("1604"), `Bearer ${token}`)
      }) : {}
    }));
    if (stryMutAct_9fa48("1607") ? false : stryMutAct_9fa48("1606") ? true : stryMutAct_9fa48("1605") ? res.ok : (stryCov_9fa48("1605", "1606", "1607"), !res.ok)) {
      if (stryMutAct_9fa48("1608")) {
        {}
      } else {
        stryCov_9fa48("1608");
        throw new Error(stryMutAct_9fa48("1610") ? `` : (stryCov_9fa48("1610"), `Download failed with status ${res.status}`));
      }
    }
    const blob = await res.blob();
    const blobUrl = URL.createObjectURL(blob);
    const a = document.createElement(stryMutAct_9fa48("1611") ? "" : (stryCov_9fa48("1611"), 'a'));
    a.href = blobUrl;
    a.download = filename;
    if (stryMutAct_9fa48("1612")) {
      ;
    } else {
      stryCov_9fa48("1612");
      document.body.appendChild(a);
    }
    if (stryMutAct_9fa48("1613")) {
      ;
    } else {
      stryCov_9fa48("1613");
      a.click();
    }
    if (stryMutAct_9fa48("1614")) {
      ;
    } else {
      stryCov_9fa48("1614");
      document.body.removeChild(a);
    }
    setTimeout(stryMutAct_9fa48("1616") ? () => undefined : (stryCov_9fa48("1616"), () => URL.revokeObjectURL(blobUrl)), 200);
  }
}