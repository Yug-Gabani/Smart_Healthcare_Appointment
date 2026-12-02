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
import type { Variants, Transition } from 'framer-motion';
export const EASE_ENTER = [0.22, 1, 0.36, 1] as const; // ease-out-quint, gentle landing
export const EASE_EXIT = [0.4, 0, 0.2, 1] as const; // ease-in-out

export const transitionEnter: Transition = stryMutAct_9fa48("194") ? {} : (stryCov_9fa48("194"), {
  duration: 0.24,
  ease: EASE_ENTER
});
export const transitionExit: Transition = stryMutAct_9fa48("195") ? {} : (stryCov_9fa48("195"), {
  duration: 0.2,
  ease: EASE_EXIT
});
export const fadeInUp: Variants = stryMutAct_9fa48("196") ? {} : (stryCov_9fa48("196"), {
  initial: stryMutAct_9fa48("197") ? {} : (stryCov_9fa48("197"), {
    opacity: 0,
    y: 8
  }),
  animate: stryMutAct_9fa48("198") ? {} : (stryCov_9fa48("198"), {
    opacity: 1,
    y: 0,
    transition: stryMutAct_9fa48("199") ? {} : (stryCov_9fa48("199"), {
      duration: 0.24,
      ease: EASE_ENTER
    })
  }),
  exit: stryMutAct_9fa48("200") ? {} : (stryCov_9fa48("200"), {
    opacity: 0,
    y: 8,
    transition: stryMutAct_9fa48("201") ? {} : (stryCov_9fa48("201"), {
      duration: 0.2,
      ease: EASE_EXIT
    })
  })
});
export const fadeIn: Variants = stryMutAct_9fa48("202") ? {} : (stryCov_9fa48("202"), {
  initial: stryMutAct_9fa48("203") ? {} : (stryCov_9fa48("203"), {
    opacity: 0
  }),
  animate: stryMutAct_9fa48("204") ? {} : (stryCov_9fa48("204"), {
    opacity: 1,
    transition: stryMutAct_9fa48("205") ? {} : (stryCov_9fa48("205"), {
      duration: 0.18,
      ease: EASE_ENTER
    })
  }),
  exit: stryMutAct_9fa48("206") ? {} : (stryCov_9fa48("206"), {
    opacity: 0,
    transition: stryMutAct_9fa48("207") ? {} : (stryCov_9fa48("207"), {
      duration: 0.15,
      ease: EASE_EXIT
    })
  })
});
export const scaleIn: Variants = stryMutAct_9fa48("208") ? {} : (stryCov_9fa48("208"), {
  initial: stryMutAct_9fa48("209") ? {} : (stryCov_9fa48("209"), {
    opacity: 0,
    scale: 0.96
  }),
  animate: stryMutAct_9fa48("210") ? {} : (stryCov_9fa48("210"), {
    opacity: 1,
    scale: 1,
    transition: stryMutAct_9fa48("211") ? {} : (stryCov_9fa48("211"), {
      duration: 0.22,
      ease: EASE_ENTER
    })
  }),
  exit: stryMutAct_9fa48("212") ? {} : (stryCov_9fa48("212"), {
    opacity: 0,
    scale: 0.96,
    transition: stryMutAct_9fa48("213") ? {} : (stryCov_9fa48("213"), {
      duration: 0.18,
      ease: EASE_EXIT
    })
  })
});
export const slideInRight: Variants = stryMutAct_9fa48("214") ? {} : (stryCov_9fa48("214"), {
  initial: stryMutAct_9fa48("215") ? {} : (stryCov_9fa48("215"), {
    x: 24,
    opacity: 0
  }),
  animate: stryMutAct_9fa48("216") ? {} : (stryCov_9fa48("216"), {
    x: 0,
    opacity: 1,
    transition: stryMutAct_9fa48("217") ? {} : (stryCov_9fa48("217"), {
      duration: 0.26,
      ease: EASE_ENTER
    })
  }),
  exit: stryMutAct_9fa48("218") ? {} : (stryCov_9fa48("218"), {
    x: 24,
    opacity: 0,
    transition: stryMutAct_9fa48("219") ? {} : (stryCov_9fa48("219"), {
      duration: 0.22,
      ease: EASE_EXIT
    })
  })
});
export const staggerContainer: Variants = stryMutAct_9fa48("220") ? {} : (stryCov_9fa48("220"), {
  initial: {},
  animate: stryMutAct_9fa48("221") ? {} : (stryCov_9fa48("221"), {
    transition: stryMutAct_9fa48("222") ? {} : (stryCov_9fa48("222"), {
      staggerChildren: 0.04,
      delayChildren: 0.05
    })
  }),
  exit: stryMutAct_9fa48("223") ? {} : (stryCov_9fa48("223"), {
    transition: stryMutAct_9fa48("224") ? {} : (stryCov_9fa48("224"), {
      staggerChildren: 0.03,
      staggerDirection: stryMutAct_9fa48("225") ? +1 : (stryCov_9fa48("225"), -1)
    })
  })
});
export const listItem: Variants = stryMutAct_9fa48("226") ? {} : (stryCov_9fa48("226"), {
  initial: stryMutAct_9fa48("227") ? {} : (stryCov_9fa48("227"), {
    opacity: 0,
    y: 6
  }),
  animate: stryMutAct_9fa48("228") ? {} : (stryCov_9fa48("228"), {
    opacity: 1,
    y: 0,
    transition: stryMutAct_9fa48("229") ? {} : (stryCov_9fa48("229"), {
      duration: 0.2,
      ease: EASE_ENTER
    })
  }),
  exit: stryMutAct_9fa48("230") ? {} : (stryCov_9fa48("230"), {
    opacity: 0,
    y: 6,
    transition: stryMutAct_9fa48("231") ? {} : (stryCov_9fa48("231"), {
      duration: 0.16,
      ease: EASE_EXIT
    })
  })
});