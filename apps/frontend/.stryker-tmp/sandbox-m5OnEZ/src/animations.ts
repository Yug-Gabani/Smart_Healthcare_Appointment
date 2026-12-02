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
import { gsap } from 'gsap';
export function initAnimations() {
  if (stryMutAct_9fa48("0")) {
    {}
  } else {
    stryCov_9fa48("0");
    const reduce = window.matchMedia(stryMutAct_9fa48("1") ? "" : (stryCov_9fa48("1"), '(prefers-reduced-motion: reduce)')).matches;

    /* Click feedback: <button data-click="shake|bounce|breathe"> */
    if (stryMutAct_9fa48("2")) {
      ;
    } else {
      stryCov_9fa48("2");
      document.querySelectorAll<HTMLElement>(stryMutAct_9fa48("3") ? "" : (stryCov_9fa48("3"), '[data-click]')).forEach(el => {
        if (stryMutAct_9fa48("4")) {
          {}
        } else {
          stryCov_9fa48("4");
          const clickType = el.dataset.click as 'shake' | 'bounce' | 'breathe';
          const cls = (stryMutAct_9fa48("5") ? {} : (stryCov_9fa48("5"), {
            shake: stryMutAct_9fa48("6") ? "" : (stryCov_9fa48("6"), 'is-shaking'),
            bounce: stryMutAct_9fa48("7") ? "" : (stryCov_9fa48("7"), 'is-bouncing'),
            breathe: stryMutAct_9fa48("8") ? "" : (stryCov_9fa48("8"), 'is-breathing')
          }))[clickType];
          if (stryMutAct_9fa48("11") ? false : stryMutAct_9fa48("10") ? true : stryMutAct_9fa48("9") ? cls : (stryCov_9fa48("9", "10", "11"), !cls)) return;
          const handler = () => {
            if (stryMutAct_9fa48("12")) {
              {}
            } else {
              stryCov_9fa48("12");
              if (stryMutAct_9fa48("13")) {
                ;
              } else {
                stryCov_9fa48("13");
                el.classList.remove(cls);
              }
              void el.offsetWidth; // trigger reflow
              if (stryMutAct_9fa48("14")) {
                ;
              } else {
                stryCov_9fa48("14");
                el.classList.add(cls);
              }
            }
          };
          el.removeEventListener(stryMutAct_9fa48("16") ? "" : (stryCov_9fa48("16"), 'click'), handler);
          el.addEventListener(stryMutAct_9fa48("18") ? "" : (stryCov_9fa48("18"), 'click'), handler);
          el.addEventListener(stryMutAct_9fa48("20") ? "" : (stryCov_9fa48("20"), 'animationend'), stryMutAct_9fa48("21") ? () => undefined : (stryCov_9fa48("21"), () => el.classList.remove(cls)));
        }
      });
    }
    /* Simple reveal when an element reaches 80% of the viewport */
    const io = new IntersectionObserver(entries => {
      if (stryMutAct_9fa48("22")) {
        {}
      } else {
        stryCov_9fa48("22");
        entries.forEach(e => {
          if (stryMutAct_9fa48("24")) {
            {}
          } else {
            stryCov_9fa48("24");
            if (stryMutAct_9fa48("26") ? false : stryMutAct_9fa48("25") ? true : (stryCov_9fa48("25", "26"), e.isIntersecting)) {
              if (stryMutAct_9fa48("27")) {
                {}
              } else {
                stryCov_9fa48("27");
                e.target.classList.add(stryMutAct_9fa48("29") ? "" : (stryCov_9fa48("29"), 'is-visible'));
                if (stryMutAct_9fa48("30")) {
                  ;
                } else {
                  stryCov_9fa48("30");
                  io.unobserve(e.target);
                }
              }
            }
          }
        });
      }
    }, stryMutAct_9fa48("31") ? {} : (stryCov_9fa48("31"), {
      rootMargin: stryMutAct_9fa48("32") ? "" : (stryCov_9fa48("32"), '0px 0px -15% 0px')
    }));
    document.querySelectorAll(stryMutAct_9fa48("34") ? "" : (stryCov_9fa48("34"), '[data-reveal]')).forEach(stryMutAct_9fa48("35") ? () => undefined : (stryCov_9fa48("35"), el => io.observe(el)));
    if (stryMutAct_9fa48("37") ? false : stryMutAct_9fa48("36") ? true : (stryCov_9fa48("36", "37"), reduce)) return;

    // Staggered badge & card entrance animation helper
    gsap.fromTo(stryMutAct_9fa48("39") ? "" : (stryCov_9fa48("39"), '.stagger-card'), stryMutAct_9fa48("40") ? {} : (stryCov_9fa48("40"), {
      opacity: 0,
      y: 15
    }), stryMutAct_9fa48("41") ? {} : (stryCov_9fa48("41"), {
      opacity: 1,
      y: 0,
      duration: 0.4,
      stagger: 0.08,
      ease: stryMutAct_9fa48("42") ? "" : (stryCov_9fa48("42"), 'power2.out')
    }));
  }
}