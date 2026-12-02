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
import type { AdminAnalyticsData, AdminAppointmentItem, AdminOverviewData, AdminPaymentItem, Appointment, Attachment, AttachmentCategory, ConsultationType, Doctor, DoctorMe, DoctorReview, DoctorStatus, Hospital, PatientHistorySummary, PatientProfile, PharmacyOrder, PharmacyOrderStatus, Prescription, PrescriptionItem, ConsultationSession, ConsultationSignalMessage, ConsultationEndRequest, CreateDoctorLeaveRequest, DoctorLeave, QueueAdvisorResponse, Role, ScheduleTemplate, Slot, TriageAssessment, User, Medicine, MedicineCategory, Cart, CommerceOrder, PharmacyCheckoutResponse, NotificationFeed, UserNotification } from '../types';
export interface TokenResponseData {
  accessToken: string;
  refreshToken: string;
  tokenType: string;
  expiresIn?: number;
  user: {
    id: string;
    email: string;
    fullName: string;
    role: Role;
  };
}
export function resolveApiBase(rawUrl?: string): string {
  if (stryMutAct_9fa48("232")) {
    {}
  } else {
    stryCov_9fa48("232");
    const cleaned = stryMutAct_9fa48("235") ? rawUrl?.replace(/\/$/, '') && '' : stryMutAct_9fa48("234") ? false : stryMutAct_9fa48("233") ? true : (stryCov_9fa48("233", "234", "235"), (stryMutAct_9fa48("236") ? rawUrl.replace(/\/$/, '') : (stryCov_9fa48("236"), rawUrl?.replace(stryMutAct_9fa48("237") ? /\// : (stryCov_9fa48("237"), /\/$/), stryMutAct_9fa48("238") ? "Stryker was here!" : (stryCov_9fa48("238"), '')))) || (stryMutAct_9fa48("239") ? "Stryker was here!" : (stryCov_9fa48("239"), '')));
    return cleaned ? (stryMutAct_9fa48("240") ? cleaned.startsWith('/api') : (stryCov_9fa48("240"), cleaned.endsWith(stryMutAct_9fa48("241") ? "" : (stryCov_9fa48("241"), '/api')))) ? cleaned : stryMutAct_9fa48("242") ? `` : (stryCov_9fa48("242"), `${cleaned}/api`) : stryMutAct_9fa48("243") ? "" : (stryCov_9fa48("243"), '/api');
  }
}
const API_BASE = resolveApiBase(import.meta.env?.VITE_API_URL as string | undefined);
function getToken(): string | null {
  if (stryMutAct_9fa48("244")) {
    {}
  } else {
    stryCov_9fa48("244");
    return localStorage.getItem(stryMutAct_9fa48("245") ? "" : (stryCov_9fa48("245"), 'pulsecare_token'));
  }
}

// --------------------------------------------------------------------------
// Silent refresh-on-401
//
// Access tokens expire after ~15 minutes. Without this, every request after
// that window gets a 401, UIs throw "unauthorized", and the user ends up
// back at /login mid-booking. To avoid that we intercept 401s here, swap
// the stored refresh token for a fresh access token via /auth/refresh, and
// transparently replay the original request.
//
// `refreshPromise` deduplicates concurrent 401s — if 5 API calls hit a
// stale token at once we only run one refresh, everyone else awaits it.
// `isRetry` guards against infinite loops: a 401 on the retry is treated
// as a real auth failure (user needs to log in again).
// --------------------------------------------------------------------------
let refreshPromise: Promise<string | null> | null = null;
async function performRefresh(): Promise<string | null> {
  if (stryMutAct_9fa48("246")) {
    {}
  } else {
    stryCov_9fa48("246");
    const refreshToken = localStorage.getItem(stryMutAct_9fa48("247") ? "" : (stryCov_9fa48("247"), 'pulsecare_refresh'));
    if (stryMutAct_9fa48("250") ? false : stryMutAct_9fa48("249") ? true : stryMutAct_9fa48("248") ? refreshToken : (stryCov_9fa48("248", "249", "250"), !refreshToken)) return null;
    try {
      if (stryMutAct_9fa48("251")) {
        {}
      } else {
        stryCov_9fa48("251");
        const res = await fetch(stryMutAct_9fa48("252") ? `` : (stryCov_9fa48("252"), `${API_BASE}/auth/refresh`), stryMutAct_9fa48("253") ? {} : (stryCov_9fa48("253"), {
          method: stryMutAct_9fa48("254") ? "" : (stryCov_9fa48("254"), 'POST'),
          headers: stryMutAct_9fa48("255") ? {} : (stryCov_9fa48("255"), {
            'Content-Type': stryMutAct_9fa48("256") ? "" : (stryCov_9fa48("256"), 'application/json')
          }),
          body: JSON.stringify(stryMutAct_9fa48("257") ? {} : (stryCov_9fa48("257"), {
            refreshToken
          }))
        }));
        if (stryMutAct_9fa48("260") ? false : stryMutAct_9fa48("259") ? true : stryMutAct_9fa48("258") ? res.ok : (stryCov_9fa48("258", "259", "260"), !res.ok)) {
          if (stryMutAct_9fa48("261")) {
            {}
          } else {
            stryCov_9fa48("261");
            // Refresh token itself is dead; wipe session so user sees /login cleanly.
            localStorage.removeItem(stryMutAct_9fa48("263") ? "" : (stryCov_9fa48("263"), 'pulsecare_token'));
            localStorage.removeItem(stryMutAct_9fa48("265") ? "" : (stryCov_9fa48("265"), 'pulsecare_refresh'));
            localStorage.removeItem(stryMutAct_9fa48("267") ? "" : (stryCov_9fa48("267"), 'pulsecare_user'));
            return null;
          }
        }
        const json = await res.json();
        const data = stryMutAct_9fa48("268") ? json?.data && json : (stryCov_9fa48("268"), (stryMutAct_9fa48("269") ? json.data : (stryCov_9fa48("269"), json?.data)) ?? json);
        if (stryMutAct_9fa48("272") ? data.accessToken : stryMutAct_9fa48("271") ? false : stryMutAct_9fa48("270") ? true : (stryCov_9fa48("270", "271", "272"), data?.accessToken)) {
          if (stryMutAct_9fa48("273")) {
            {}
          } else {
            stryCov_9fa48("273");
            localStorage.setItem(stryMutAct_9fa48("275") ? "" : (stryCov_9fa48("275"), 'pulsecare_token'), data.accessToken);
            if (stryMutAct_9fa48("277") ? false : stryMutAct_9fa48("276") ? true : (stryCov_9fa48("276", "277"), data.refreshToken)) {
              if (stryMutAct_9fa48("278")) {
                {}
              } else {
                stryCov_9fa48("278");
                localStorage.setItem(stryMutAct_9fa48("280") ? "" : (stryCov_9fa48("280"), 'pulsecare_refresh'), data.refreshToken);
              }
            }
            if (stryMutAct_9fa48("282") ? false : stryMutAct_9fa48("281") ? true : (stryCov_9fa48("281", "282"), data.user)) {
              if (stryMutAct_9fa48("283")) {
                {}
              } else {
                stryCov_9fa48("283");
                localStorage.setItem(stryMutAct_9fa48("285") ? "" : (stryCov_9fa48("285"), 'pulsecare_user'), JSON.stringify(data.user));
              }
            }
            return data.accessToken as string;
          }
        }
        return null;
      }
    } catch {
      if (stryMutAct_9fa48("286")) {
        {}
      } else {
        stryCov_9fa48("286");
        return null;
      }
    }
  }
}
async function request<T>(path: string, init: RequestInit = {}, isRetry = stryMutAct_9fa48("287") ? true : (stryCov_9fa48("287"), false)): Promise<T> {
  if (stryMutAct_9fa48("288")) {
    {}
  } else {
    stryCov_9fa48("288");
    const token = getToken();
    const headers: Record<string, string> = stryMutAct_9fa48("289") ? {} : (stryCov_9fa48("289"), {
      'Content-Type': stryMutAct_9fa48("290") ? "" : (stryCov_9fa48("290"), 'application/json'),
      ...(init.headers as Record<string, string> | undefined)
    });
    if (stryMutAct_9fa48("292") ? false : stryMutAct_9fa48("291") ? true : (stryCov_9fa48("291", "292"), token)) headers.Authorization = stryMutAct_9fa48("293") ? `` : (stryCov_9fa48("293"), `Bearer ${token}`);
    const res = await fetch(stryMutAct_9fa48("294") ? `` : (stryCov_9fa48("294"), `${API_BASE}${path}`), stryMutAct_9fa48("295") ? {} : (stryCov_9fa48("295"), {
      ...init,
      headers
    }));

    // 401 on a request that had a token AND wasn't already a retry attempt:
    // try a silent refresh and replay. Skip for auth endpoints themselves.
    if (stryMutAct_9fa48("298") ? res.status === 401 && !isRetry && token || !path.startsWith('/auth/') : stryMutAct_9fa48("297") ? false : stryMutAct_9fa48("296") ? true : (stryCov_9fa48("296", "297", "298"), (stryMutAct_9fa48("300") ? res.status === 401 && !isRetry || token : stryMutAct_9fa48("299") ? true : (stryCov_9fa48("299", "300"), (stryMutAct_9fa48("302") ? res.status === 401 || !isRetry : stryMutAct_9fa48("301") ? true : (stryCov_9fa48("301", "302"), (stryMutAct_9fa48("304") ? res.status !== 401 : stryMutAct_9fa48("303") ? true : (stryCov_9fa48("303", "304"), res.status === 401)) && (stryMutAct_9fa48("305") ? isRetry : (stryCov_9fa48("305"), !isRetry)))) && token)) && (stryMutAct_9fa48("306") ? path.startsWith('/auth/') : (stryCov_9fa48("306"), !(stryMutAct_9fa48("307") ? path.endsWith('/auth/') : (stryCov_9fa48("307"), path.startsWith(stryMutAct_9fa48("308") ? "" : (stryCov_9fa48("308"), '/auth/')))))))) {
      if (stryMutAct_9fa48("309")) {
        {}
      } else {
        stryCov_9fa48("309");
        if (stryMutAct_9fa48("312") ? false : stryMutAct_9fa48("311") ? true : stryMutAct_9fa48("310") ? refreshPromise : (stryCov_9fa48("310", "311", "312"), !refreshPromise)) {
          if (stryMutAct_9fa48("313")) {
            {}
          } else {
            stryCov_9fa48("313");
            refreshPromise = performRefresh().finally(() => {
              if (stryMutAct_9fa48("314")) {
                {}
              } else {
                stryCov_9fa48("314");
                refreshPromise = null;
              }
            });
          }
        }
        const newToken = await refreshPromise;
        if (stryMutAct_9fa48("316") ? false : stryMutAct_9fa48("315") ? true : (stryCov_9fa48("315", "316"), newToken)) {
          if (stryMutAct_9fa48("317")) {
            {}
          } else {
            stryCov_9fa48("317");
            return request<T>(path, init, stryMutAct_9fa48("318") ? false : (stryCov_9fa48("318"), true));
          }
        }
      }
    }
    const text = await res.text();
    const json = text ? JSON.parse(text) : {};
    if (stryMutAct_9fa48("321") ? false : stryMutAct_9fa48("320") ? true : stryMutAct_9fa48("319") ? res.ok : (stryCov_9fa48("319", "320", "321"), !res.ok)) {
      if (stryMutAct_9fa48("322")) {
        {}
      } else {
        stryCov_9fa48("322");
        let message = stryMutAct_9fa48("325") ? (json.message || json.error || res.statusText) && 'Request failed' : stryMutAct_9fa48("324") ? false : stryMutAct_9fa48("323") ? true : (stryCov_9fa48("323", "324", "325"), (stryMutAct_9fa48("327") ? (json.message || json.error) && res.statusText : stryMutAct_9fa48("326") ? false : (stryCov_9fa48("326", "327"), (stryMutAct_9fa48("329") ? json.message && json.error : stryMutAct_9fa48("328") ? false : (stryCov_9fa48("328", "329"), json.message || json.error)) || res.statusText)) || (stryMutAct_9fa48("330") ? "" : (stryCov_9fa48("330"), 'Request failed')));
        if (stryMutAct_9fa48("333") ? json.fieldErrors && Array.isArray(json.fieldErrors) || json.fieldErrors.length > 0 : stryMutAct_9fa48("332") ? false : stryMutAct_9fa48("331") ? true : (stryCov_9fa48("331", "332", "333"), (stryMutAct_9fa48("335") ? json.fieldErrors || Array.isArray(json.fieldErrors) : stryMutAct_9fa48("334") ? true : (stryCov_9fa48("334", "335"), json.fieldErrors && Array.isArray(json.fieldErrors))) && (stryMutAct_9fa48("338") ? json.fieldErrors.length <= 0 : stryMutAct_9fa48("337") ? json.fieldErrors.length >= 0 : stryMutAct_9fa48("336") ? true : (stryCov_9fa48("336", "337", "338"), json.fieldErrors.length > 0)))) {
          if (stryMutAct_9fa48("339")) {
            {}
          } else {
            stryCov_9fa48("339");
            const first = json.fieldErrors[0];
            message = stryMutAct_9fa48("340") ? `` : (stryCov_9fa48("340"), `${first.field}: ${first.message}`);
          }
        }
        const err = new Error(message) as Error & {
          status?: number;
        };
        err.status = res.status;
        throw err;
      }
    }
    // Backend wraps everything in ApiResponse { success, data, message, timestamp }
    return (json?.data ?? json) as T;
  }
}
export const authApi = stryMutAct_9fa48("341") ? {} : (stryCov_9fa48("341"), {
  async login(email: string, password: string): Promise<TokenResponseData> {
    if (stryMutAct_9fa48("342")) {
      {}
    } else {
      stryCov_9fa48("342");
      return request<TokenResponseData>(stryMutAct_9fa48("343") ? "" : (stryCov_9fa48("343"), '/auth/login'), stryMutAct_9fa48("344") ? {} : (stryCov_9fa48("344"), {
        method: stryMutAct_9fa48("345") ? "" : (stryCov_9fa48("345"), 'POST'),
        body: JSON.stringify(stryMutAct_9fa48("346") ? {} : (stryCov_9fa48("346"), {
          email,
          password
        }))
      }));
    }
  },
  async register(data: {
    email: string;
    password: string;
    fullName: string;
    phone?: string;
    role: Role;
    // doctor-only
    specialty?: string;
    hospitalName?: string;
    hospitalId?: string;
    registrationNumber?: string;
  }): Promise<TokenResponseData> {
    if (stryMutAct_9fa48("347")) {
      {}
    } else {
      stryCov_9fa48("347");
      return request<TokenResponseData>(stryMutAct_9fa48("348") ? "" : (stryCov_9fa48("348"), '/auth/register'), stryMutAct_9fa48("349") ? {} : (stryCov_9fa48("349"), {
        method: stryMutAct_9fa48("350") ? "" : (stryCov_9fa48("350"), 'POST'),
        body: JSON.stringify(data)
      }));
    }
  },
  async getMe(_accessToken?: string): Promise<User> {
    if (stryMutAct_9fa48("351")) {
      {}
    } else {
      stryCov_9fa48("351");
      return request<User>(stryMutAct_9fa48("352") ? "" : (stryCov_9fa48("352"), '/auth/me'));
    }
  },
  async requestPasswordReset(email: string): Promise<void> {
    if (stryMutAct_9fa48("353")) {
      {}
    } else {
      stryCov_9fa48("353");
      // The server intentionally returns the same success response whether or not the
      // email is registered, so we don't branch on the body here.
      await request<null>(stryMutAct_9fa48("354") ? "" : (stryCov_9fa48("354"), '/auth/password-reset/request'), stryMutAct_9fa48("355") ? {} : (stryCov_9fa48("355"), {
        method: stryMutAct_9fa48("356") ? "" : (stryCov_9fa48("356"), 'POST'),
        body: JSON.stringify(stryMutAct_9fa48("357") ? {} : (stryCov_9fa48("357"), {
          email
        }))
      }));
    }
  },
  async confirmPasswordReset(token: string, newPassword: string): Promise<void> {
    if (stryMutAct_9fa48("358")) {
      {}
    } else {
      stryCov_9fa48("358");
      await request<null>(stryMutAct_9fa48("359") ? "" : (stryCov_9fa48("359"), '/auth/password-reset/confirm'), stryMutAct_9fa48("360") ? {} : (stryCov_9fa48("360"), {
        method: stryMutAct_9fa48("361") ? "" : (stryCov_9fa48("361"), 'POST'),
        body: JSON.stringify(stryMutAct_9fa48("362") ? {} : (stryCov_9fa48("362"), {
          token,
          newPassword
        }))
      }));
    }
  },
  async requestPasswordOtp(email: string): Promise<void> {
    if (stryMutAct_9fa48("363")) {
      {}
    } else {
      stryCov_9fa48("363");
      await request<null>(stryMutAct_9fa48("364") ? "" : (stryCov_9fa48("364"), '/auth/password-reset/otp-request'), stryMutAct_9fa48("365") ? {} : (stryCov_9fa48("365"), {
        method: stryMutAct_9fa48("366") ? "" : (stryCov_9fa48("366"), 'POST'),
        body: JSON.stringify(stryMutAct_9fa48("367") ? {} : (stryCov_9fa48("367"), {
          email
        }))
      }));
    }
  },
  async verifyPasswordOtp(email: string, otp: string): Promise<void> {
    if (stryMutAct_9fa48("368")) {
      {}
    } else {
      stryCov_9fa48("368");
      await request<null>(stryMutAct_9fa48("369") ? "" : (stryCov_9fa48("369"), '/auth/password-reset/verify-otp'), stryMutAct_9fa48("370") ? {} : (stryCov_9fa48("370"), {
        method: stryMutAct_9fa48("371") ? "" : (stryCov_9fa48("371"), 'POST'),
        body: JSON.stringify(stryMutAct_9fa48("372") ? {} : (stryCov_9fa48("372"), {
          email,
          otp
        }))
      }));
    }
  },
  async confirmPasswordOtp(email: string, otp: string, newPassword: string): Promise<void> {
    if (stryMutAct_9fa48("373")) {
      {}
    } else {
      stryCov_9fa48("373");
      await request<null>(stryMutAct_9fa48("374") ? "" : (stryCov_9fa48("374"), '/auth/password-reset/confirm-otp'), stryMutAct_9fa48("375") ? {} : (stryCov_9fa48("375"), {
        method: stryMutAct_9fa48("376") ? "" : (stryCov_9fa48("376"), 'POST'),
        body: JSON.stringify(stryMutAct_9fa48("377") ? {} : (stryCov_9fa48("377"), {
          email,
          otp,
          newPassword
        }))
      }));
    }
  },
  async instantPasswordReset(email: string, newPassword: string): Promise<void> {
    if (stryMutAct_9fa48("378")) {
      {}
    } else {
      stryCov_9fa48("378");
      await request<null>(stryMutAct_9fa48("379") ? "" : (stryCov_9fa48("379"), '/auth/password-reset/instant'), stryMutAct_9fa48("380") ? {} : (stryCov_9fa48("380"), {
        method: stryMutAct_9fa48("381") ? "" : (stryCov_9fa48("381"), 'POST'),
        body: JSON.stringify(stryMutAct_9fa48("382") ? {} : (stryCov_9fa48("382"), {
          email,
          newPassword
        }))
      }));
    }
  },
  async logout(_accessToken?: string): Promise<void> {
    if (stryMutAct_9fa48("383")) {
      {}
    } else {
      stryCov_9fa48("383");
      const token = getToken();
      if (stryMutAct_9fa48("385") ? false : stryMutAct_9fa48("384") ? true : (stryCov_9fa48("384", "385"), token)) {
        if (stryMutAct_9fa48("386")) {
          {}
        } else {
          stryCov_9fa48("386");
          try {
            if (stryMutAct_9fa48("387")) {
              {}
            } else {
              stryCov_9fa48("387");
              await fetch(stryMutAct_9fa48("388") ? `` : (stryCov_9fa48("388"), `${API_BASE}/auth/logout`), stryMutAct_9fa48("389") ? {} : (stryCov_9fa48("389"), {
                method: stryMutAct_9fa48("390") ? "" : (stryCov_9fa48("390"), 'POST'),
                headers: stryMutAct_9fa48("391") ? {} : (stryCov_9fa48("391"), {
                  Authorization: stryMutAct_9fa48("392") ? `` : (stryCov_9fa48("392"), `Bearer ${token}`)
                })
              }));
            }
          } catch {
            /* silent */
          }
        }
      }
      localStorage.removeItem(stryMutAct_9fa48("394") ? "" : (stryCov_9fa48("394"), 'pulsecare_token'));
      localStorage.removeItem(stryMutAct_9fa48("396") ? "" : (stryCov_9fa48("396"), 'pulsecare_refresh'));
      localStorage.removeItem(stryMutAct_9fa48("398") ? "" : (stryCov_9fa48("398"), 'pulsecare_user'));
    }
  },
  saveAuth(data: TokenResponseData) {
    if (stryMutAct_9fa48("399")) {
      {}
    } else {
      stryCov_9fa48("399");
      localStorage.setItem(stryMutAct_9fa48("401") ? "" : (stryCov_9fa48("401"), 'pulsecare_token'), data.accessToken);
      localStorage.setItem(stryMutAct_9fa48("403") ? "" : (stryCov_9fa48("403"), 'pulsecare_refresh'), data.refreshToken);
      localStorage.setItem(stryMutAct_9fa48("405") ? "" : (stryCov_9fa48("405"), 'pulsecare_user'), JSON.stringify(data.user));
    }
  },
  getSavedAuth(): {
    token: string | null;
    user: User | null;
  } {
    if (stryMutAct_9fa48("406")) {
      {}
    } else {
      stryCov_9fa48("406");
      const token = localStorage.getItem(stryMutAct_9fa48("407") ? "" : (stryCov_9fa48("407"), 'pulsecare_token'));
      const userStr = localStorage.getItem(stryMutAct_9fa48("408") ? "" : (stryCov_9fa48("408"), 'pulsecare_user'));
      let user: User | null = null;
      if (stryMutAct_9fa48("410") ? false : stryMutAct_9fa48("409") ? true : (stryCov_9fa48("409", "410"), userStr)) {
        if (stryMutAct_9fa48("411")) {
          {}
        } else {
          stryCov_9fa48("411");
          try {
            if (stryMutAct_9fa48("412")) {
              {}
            } else {
              stryCov_9fa48("412");
              user = JSON.parse(userStr);
            }
          } catch {
            if (stryMutAct_9fa48("413")) {
              {}
            } else {
              stryCov_9fa48("413");
              user = null;
            }
          }
        }
      }
      return stryMutAct_9fa48("414") ? {} : (stryCov_9fa48("414"), {
        token,
        user
      });
    }
  },
  async checkHealth(): Promise<boolean> {
    if (stryMutAct_9fa48("415")) {
      {}
    } else {
      stryCov_9fa48("415");
      try {
        if (stryMutAct_9fa48("416")) {
          {}
        } else {
          stryCov_9fa48("416");
          const res = await fetch(stryMutAct_9fa48("417") ? `` : (stryCov_9fa48("417"), `${API_BASE}/auth/login`), stryMutAct_9fa48("418") ? {} : (stryCov_9fa48("418"), {
            method: stryMutAct_9fa48("419") ? "" : (stryCov_9fa48("419"), 'POST'),
            headers: stryMutAct_9fa48("420") ? {} : (stryCov_9fa48("420"), {
              'Content-Type': stryMutAct_9fa48("421") ? "" : (stryCov_9fa48("421"), 'application/json')
            }),
            body: JSON.stringify(stryMutAct_9fa48("422") ? {} : (stryCov_9fa48("422"), {
              email: stryMutAct_9fa48("423") ? "" : (stryCov_9fa48("423"), 'probe@probe.com'),
              password: stryMutAct_9fa48("424") ? "" : (stryCov_9fa48("424"), 'probe')
            }))
          }));
          return stryMutAct_9fa48("427") ? res.status === 401 && res.status === 200 : stryMutAct_9fa48("426") ? false : stryMutAct_9fa48("425") ? true : (stryCov_9fa48("425", "426", "427"), (stryMutAct_9fa48("429") ? res.status !== 401 : stryMutAct_9fa48("428") ? false : (stryCov_9fa48("428", "429"), res.status === 401)) || (stryMutAct_9fa48("431") ? res.status !== 200 : stryMutAct_9fa48("430") ? false : (stryCov_9fa48("430", "431"), res.status === 200)));
        }
      } catch {
        if (stryMutAct_9fa48("432")) {
          {}
        } else {
          stryCov_9fa48("432");
          return stryMutAct_9fa48("433") ? true : (stryCov_9fa48("433"), false);
        }
      }
    }
  }
});
export const doctorsApi = stryMutAct_9fa48("434") ? {} : (stryCov_9fa48("434"), {
  list: (specialty?: string, hospitalId?: string): Promise<Doctor[]> => {
    if (stryMutAct_9fa48("435")) {
      {}
    } else {
      stryCov_9fa48("435");
      const params = new URLSearchParams();
      if (stryMutAct_9fa48("437") ? false : stryMutAct_9fa48("436") ? true : (stryCov_9fa48("436", "437"), specialty)) params.set(stryMutAct_9fa48("439") ? "" : (stryCov_9fa48("439"), 'specialty'), specialty);
      if (stryMutAct_9fa48("441") ? false : stryMutAct_9fa48("440") ? true : (stryCov_9fa48("440", "441"), hospitalId)) params.set(stryMutAct_9fa48("443") ? "" : (stryCov_9fa48("443"), 'hospitalId'), hospitalId);
      const qs = params.toString();
      return request<Doctor[]>(stryMutAct_9fa48("444") ? `` : (stryCov_9fa48("444"), `/v1/doctors${qs ? stryMutAct_9fa48("445") ? `` : (stryCov_9fa48("445"), `?${qs}`) : stryMutAct_9fa48("446") ? "Stryker was here!" : (stryCov_9fa48("446"), '')}`));
    }
  },
  get: stryMutAct_9fa48("447") ? () => undefined : (stryCov_9fa48("447"), (id: string): Promise<Doctor> => request<Doctor>(stryMutAct_9fa48("448") ? `` : (stryCov_9fa48("448"), `/v1/doctors/${id}`))),
  slots: stryMutAct_9fa48("449") ? () => undefined : (stryCov_9fa48("449"), (id: string): Promise<Slot[]> => request<Slot[]>(stryMutAct_9fa48("450") ? `` : (stryCov_9fa48("450"), `/v1/doctors/${id}/slots`)))
});
export interface SlotHoldResponse {
  slotId: string;
  success: boolean;
  heldByYou: boolean;
  remainingHoldSeconds: number;
  message: string;
}
export const slotsApi = stryMutAct_9fa48("451") ? {} : (stryCov_9fa48("451"), {
  hold: stryMutAct_9fa48("452") ? () => undefined : (stryCov_9fa48("452"), (slotId: string, holdTtlSeconds: number = 600): Promise<SlotHoldResponse> => request<SlotHoldResponse>(stryMutAct_9fa48("453") ? `` : (stryCov_9fa48("453"), `/v1/slots/${slotId}/hold`), stryMutAct_9fa48("454") ? {} : (stryCov_9fa48("454"), {
    method: stryMutAct_9fa48("455") ? "" : (stryCov_9fa48("455"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("456") ? {} : (stryCov_9fa48("456"), {
      holdTtlSeconds
    }))
  }))),
  release: stryMutAct_9fa48("457") ? () => undefined : (stryCov_9fa48("457"), (slotId: string): Promise<boolean> => request<boolean>(stryMutAct_9fa48("458") ? `` : (stryCov_9fa48("458"), `/v1/slots/${slotId}/hold`), stryMutAct_9fa48("459") ? {} : (stryCov_9fa48("459"), {
    method: stryMutAct_9fa48("460") ? "" : (stryCov_9fa48("460"), 'DELETE')
  }))),
  status: stryMutAct_9fa48("461") ? () => undefined : (stryCov_9fa48("461"), (slotId: string): Promise<{
    onHold: boolean;
    heldByYou: boolean;
    remainingSeconds: number;
  }> => request<{
    onHold: boolean;
    heldByYou: boolean;
    remainingSeconds: number;
  }>(stryMutAct_9fa48("462") ? `` : (stryCov_9fa48("462"), `/v1/slots/${slotId}/hold-status`)))
});

/** Public (no auth) hospital search for the landing page. */
export const publicHospitalsApi = stryMutAct_9fa48("463") ? {} : (stryCov_9fa48("463"), {
  search: (opts: {
    q?: string;
    city?: string;
    limit?: number;
  } = {}): Promise<Hospital[]> => {
    if (stryMutAct_9fa48("464")) {
      {}
    } else {
      stryCov_9fa48("464");
      const params = new URLSearchParams();
      if (stryMutAct_9fa48("466") ? false : stryMutAct_9fa48("465") ? true : (stryCov_9fa48("465", "466"), opts.q)) params.set(stryMutAct_9fa48("468") ? "" : (stryCov_9fa48("468"), 'q'), opts.q);
      if (stryMutAct_9fa48("470") ? false : stryMutAct_9fa48("469") ? true : (stryCov_9fa48("469", "470"), opts.city)) params.set(stryMutAct_9fa48("472") ? "" : (stryCov_9fa48("472"), 'city'), opts.city);
      if (stryMutAct_9fa48("474") ? false : stryMutAct_9fa48("473") ? true : (stryCov_9fa48("473", "474"), opts.limit)) params.set(stryMutAct_9fa48("476") ? "" : (stryCov_9fa48("476"), 'limit'), String(opts.limit));
      const qs = params.toString();
      return fetch(stryMutAct_9fa48("477") ? `` : (stryCov_9fa48("477"), `/api/v1/hospitals/public/search${qs ? stryMutAct_9fa48("478") ? `` : (stryCov_9fa48("478"), `?${qs}`) : stryMutAct_9fa48("479") ? "Stryker was here!" : (stryCov_9fa48("479"), '')}`)).then(stryMutAct_9fa48("480") ? () => undefined : (stryCov_9fa48("480"), r => r.json())).then(stryMutAct_9fa48("481") ? () => undefined : (stryCov_9fa48("481"), j => (j?.data ?? []) as Hospital[]));
    }
  },
  get: stryMutAct_9fa48("482") ? () => undefined : (stryCov_9fa48("482"), (id: string): Promise<Hospital> => fetch(stryMutAct_9fa48("483") ? `` : (stryCov_9fa48("483"), `/api/v1/hospitals/public/${id}`)).then(stryMutAct_9fa48("484") ? () => undefined : (stryCov_9fa48("484"), r => r.json())).then(stryMutAct_9fa48("485") ? () => undefined : (stryCov_9fa48("485"), j => j.data as Hospital)))
});
export const hospitalsApi = stryMutAct_9fa48("486") ? {} : (stryCov_9fa48("486"), {
  search: (opts: {
    q?: string;
    state?: string;
    city?: string;
    specialty?: string;
    limit?: number;
  } = {}): Promise<Hospital[]> => {
    if (stryMutAct_9fa48("487")) {
      {}
    } else {
      stryCov_9fa48("487");
      const params = new URLSearchParams();
      if (stryMutAct_9fa48("489") ? false : stryMutAct_9fa48("488") ? true : (stryCov_9fa48("488", "489"), opts.q)) params.set(stryMutAct_9fa48("491") ? "" : (stryCov_9fa48("491"), 'q'), opts.q);
      if (stryMutAct_9fa48("493") ? false : stryMutAct_9fa48("492") ? true : (stryCov_9fa48("492", "493"), opts.state)) params.set(stryMutAct_9fa48("495") ? "" : (stryCov_9fa48("495"), 'state'), opts.state);
      if (stryMutAct_9fa48("497") ? false : stryMutAct_9fa48("496") ? true : (stryCov_9fa48("496", "497"), opts.city)) params.set(stryMutAct_9fa48("499") ? "" : (stryCov_9fa48("499"), 'city'), opts.city);
      if (stryMutAct_9fa48("501") ? false : stryMutAct_9fa48("500") ? true : (stryCov_9fa48("500", "501"), opts.specialty)) params.set(stryMutAct_9fa48("503") ? "" : (stryCov_9fa48("503"), 'specialty'), opts.specialty);
      if (stryMutAct_9fa48("505") ? false : stryMutAct_9fa48("504") ? true : (stryCov_9fa48("504", "505"), opts.limit)) params.set(stryMutAct_9fa48("507") ? "" : (stryCov_9fa48("507"), 'limit'), String(opts.limit));
      const qs = params.toString();
      return request<Hospital[]>(stryMutAct_9fa48("508") ? `` : (stryCov_9fa48("508"), `/v1/hospitals${qs ? stryMutAct_9fa48("509") ? `` : (stryCov_9fa48("509"), `?${qs}`) : stryMutAct_9fa48("510") ? "Stryker was here!" : (stryCov_9fa48("510"), '')}`));
    }
  },
  get: stryMutAct_9fa48("511") ? () => undefined : (stryCov_9fa48("511"), (id: string): Promise<Hospital> => request<Hospital>(stryMutAct_9fa48("512") ? `` : (stryCov_9fa48("512"), `/v1/hospitals/${id}`))),
  states: stryMutAct_9fa48("513") ? () => undefined : (stryCov_9fa48("513"), (): Promise<string[]> => request<string[]>(stryMutAct_9fa48("514") ? "" : (stryCov_9fa48("514"), '/v1/hospitals/states'))),
  cities: stryMutAct_9fa48("515") ? () => undefined : (stryCov_9fa48("515"), (state?: string): Promise<string[]> => request<string[]>(stryMutAct_9fa48("516") ? `` : (stryCov_9fa48("516"), `/v1/hospitals/cities${state ? stryMutAct_9fa48("517") ? `` : (stryCov_9fa48("517"), `?state=${encodeURIComponent(state)}`) : stryMutAct_9fa48("518") ? "Stryker was here!" : (stryCov_9fa48("518"), '')}`)))
});
export const profileApi = stryMutAct_9fa48("519") ? {} : (stryCov_9fa48("519"), {
  get: stryMutAct_9fa48("520") ? () => undefined : (stryCov_9fa48("520"), (): Promise<PatientProfile> => request<PatientProfile>(stryMutAct_9fa48("521") ? "" : (stryCov_9fa48("521"), '/v1/users/me/profile'))),
  update: stryMutAct_9fa48("522") ? () => undefined : (stryCov_9fa48("522"), (body: Partial<Omit<PatientProfile, 'id' | 'email'>>): Promise<PatientProfile> => request<PatientProfile>(stryMutAct_9fa48("523") ? "" : (stryCov_9fa48("523"), '/v1/users/me/profile'), stryMutAct_9fa48("524") ? {} : (stryCov_9fa48("524"), {
    method: stryMutAct_9fa48("525") ? "" : (stryCov_9fa48("525"), 'PUT'),
    body: JSON.stringify(body)
  })))
});
export interface TriageRequestBody {
  chiefComplaint: string;
  symptoms: string[];
  durationDays: number;
  painLevel: number;
  fever: boolean;
  chestPain: boolean;
  shortnessOfBreath: boolean;
}
export const triageApi = stryMutAct_9fa48("526") ? {} : (stryCov_9fa48("526"), {
  assess: stryMutAct_9fa48("527") ? () => undefined : (stryCov_9fa48("527"), (body: TriageRequestBody): Promise<TriageAssessment> => request<TriageAssessment>(stryMutAct_9fa48("528") ? "" : (stryCov_9fa48("528"), '/v1/triage/assess'), stryMutAct_9fa48("529") ? {} : (stryCov_9fa48("529"), {
    method: stryMutAct_9fa48("530") ? "" : (stryCov_9fa48("530"), 'POST'),
    body: JSON.stringify(body)
  })))
});
export interface BookAppointmentBody {
  doctorId: string;
  slotId: string;
  assessmentId?: string;
  consultationType: ConsultationType;
  attachmentIds?: string[];
  // DB id of the PaymentOrder that funded this booking. Required by the
  // backend payment gate in prod; we take it from createOrder's response
  // (paymentOrderId) or verify's response, whichever the flow produced last.
  paymentOrderId?: string;
}
export type DoctorAction = 'ACCEPT' | 'START' | 'COMPLETE' | 'NO_SHOW' | 'OVERRIDE_URGENCY';
export interface PatchAppointmentBody {
  action: DoctorAction;
  urgency?: 'EMERGENCY' | 'URGENT' | 'ROUTINE';
  reason?: string;
  notes?: string;
}
export const appointmentsApi = stryMutAct_9fa48("531") ? {} : (stryCov_9fa48("531"), {
  book: stryMutAct_9fa48("532") ? () => undefined : (stryCov_9fa48("532"), (body: BookAppointmentBody): Promise<Appointment> => request<Appointment>(stryMutAct_9fa48("533") ? "" : (stryCov_9fa48("533"), '/v1/appointments'), stryMutAct_9fa48("534") ? {} : (stryCov_9fa48("534"), {
    method: stryMutAct_9fa48("535") ? "" : (stryCov_9fa48("535"), 'POST'),
    body: JSON.stringify(body)
  }))),
  mine: stryMutAct_9fa48("536") ? () => undefined : (stryCov_9fa48("536"), (): Promise<Appointment[]> => request<Appointment[]>(stryMutAct_9fa48("537") ? "" : (stryCov_9fa48("537"), '/v1/appointments/me'))),
  get: stryMutAct_9fa48("538") ? () => undefined : (stryCov_9fa48("538"), (id: string): Promise<Appointment> => request<Appointment>(stryMutAct_9fa48("539") ? `` : (stryCov_9fa48("539"), `/v1/appointments/${id}`))),
  cancel: stryMutAct_9fa48("540") ? () => undefined : (stryCov_9fa48("540"), (id: string): Promise<Appointment> => request<Appointment>(stryMutAct_9fa48("541") ? `` : (stryCov_9fa48("541"), `/v1/appointments/${id}/cancel`), stryMutAct_9fa48("542") ? {} : (stryCov_9fa48("542"), {
    method: stryMutAct_9fa48("543") ? "" : (stryCov_9fa48("543"), 'PATCH')
  }))),
  reschedule: stryMutAct_9fa48("544") ? () => undefined : (stryCov_9fa48("544"), (id: string, newSlotId: string): Promise<Appointment> => request<Appointment>(stryMutAct_9fa48("545") ? `` : (stryCov_9fa48("545"), `/v1/appointments/${id}/reschedule`), stryMutAct_9fa48("546") ? {} : (stryCov_9fa48("546"), {
    method: stryMutAct_9fa48("547") ? "" : (stryCov_9fa48("547"), 'PATCH'),
    body: JSON.stringify(stryMutAct_9fa48("548") ? {} : (stryCov_9fa48("548"), {
      newSlotId
    }))
  }))),
  bookFollowUp: stryMutAct_9fa48("549") ? () => undefined : (stryCov_9fa48("549"), (body: {
    originalAppointmentId: string;
    slotId: string;
    consultationType: ConsultationType;
  }): Promise<Appointment> => request<Appointment>(stryMutAct_9fa48("550") ? "" : (stryCov_9fa48("550"), '/v1/appointments/follow-up'), stryMutAct_9fa48("551") ? {} : (stryCov_9fa48("551"), {
    method: stryMutAct_9fa48("552") ? "" : (stryCov_9fa48("552"), 'POST'),
    body: JSON.stringify(body)
  }))),
  doctorQueue: stryMutAct_9fa48("553") ? () => undefined : (stryCov_9fa48("553"), (scope: 'active' | 'past' | 'all' = stryMutAct_9fa48("554") ? "" : (stryCov_9fa48("554"), 'active')): Promise<Appointment[]> => request<Appointment[]>(stryMutAct_9fa48("555") ? `` : (stryCov_9fa48("555"), `/v1/appointments/queue?scope=${scope}`))),
  doctorAction: stryMutAct_9fa48("556") ? () => undefined : (stryCov_9fa48("556"), (id: string, body: PatchAppointmentBody): Promise<Appointment> => request<Appointment>(stryMutAct_9fa48("557") ? `` : (stryCov_9fa48("557"), `/v1/appointments/${id}`), stryMutAct_9fa48("558") ? {} : (stryCov_9fa48("558"), {
    method: stryMutAct_9fa48("559") ? "" : (stryCov_9fa48("559"), 'PATCH'),
    body: JSON.stringify(body)
  }))),
  getPatientHistorySummary: stryMutAct_9fa48("560") ? () => undefined : (stryCov_9fa48("560"), (id: string): Promise<PatientHistorySummary> => request<PatientHistorySummary>(stryMutAct_9fa48("561") ? `` : (stryCov_9fa48("561"), `/v1/appointments/${id}/patient-history-summary`))),
  checkIn: stryMutAct_9fa48("562") ? () => undefined : (stryCov_9fa48("562"), (id: string) => request<{
    appointmentId: string;
    queueStatus: string;
    message: string;
  }>(stryMutAct_9fa48("563") ? `` : (stryCov_9fa48("563"), `/v1/appointments/${id}/check-in`), stryMutAct_9fa48("564") ? {} : (stryCov_9fa48("564"), {
    method: stryMutAct_9fa48("565") ? "" : (stryCov_9fa48("565"), 'POST')
  }))),
  claim: stryMutAct_9fa48("566") ? () => undefined : (stryCov_9fa48("566"), (id: string) => request<{
    appointmentId: string;
    queueStatus: string;
    message: string;
  }>(stryMutAct_9fa48("567") ? `` : (stryCov_9fa48("567"), `/v1/appointments/${id}/claim`), stryMutAct_9fa48("568") ? {} : (stryCov_9fa48("568"), {
    method: stryMutAct_9fa48("569") ? "" : (stryCov_9fa48("569"), 'POST')
  }))),
  release: stryMutAct_9fa48("570") ? () => undefined : (stryCov_9fa48("570"), (id: string) => request<{
    appointmentId: string;
    queueStatus: string;
    message: string;
  }>(stryMutAct_9fa48("571") ? `` : (stryCov_9fa48("571"), `/v1/appointments/${id}/release`), stryMutAct_9fa48("572") ? {} : (stryCov_9fa48("572"), {
    method: stryMutAct_9fa48("573") ? "" : (stryCov_9fa48("573"), 'POST')
  }))),
  activeWaitingRoom: stryMutAct_9fa48("574") ? () => undefined : (stryCov_9fa48("574"), (): Promise<Appointment[]> => request<Appointment[]>(stryMutAct_9fa48("575") ? "" : (stryCov_9fa48("575"), '/v1/appointments/queue/active-waiting-room')))
});
export const earlyInvitationsApi = stryMutAct_9fa48("576") ? {} : (stryCov_9fa48("576"), {
  mine: stryMutAct_9fa48("577") ? () => undefined : (stryCov_9fa48("577"), () => request<{
    id: string;
    appointmentId: string;
    status: string;
    expiresAt: string;
  }[]>(stryMutAct_9fa48("578") ? "" : (stryCov_9fa48("578"), '/v1/early-invitations'))),
  send: stryMutAct_9fa48("579") ? () => undefined : (stryCov_9fa48("579"), (appointmentId: string) => request<unknown>(stryMutAct_9fa48("580") ? "" : (stryCov_9fa48("580"), '/v1/early-invitations'), stryMutAct_9fa48("581") ? {} : (stryCov_9fa48("581"), {
    method: stryMutAct_9fa48("582") ? "" : (stryCov_9fa48("582"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("583") ? {} : (stryCov_9fa48("583"), {
      appointmentId
    }))
  }))),
  accept: stryMutAct_9fa48("584") ? () => undefined : (stryCov_9fa48("584"), (id: string) => request<unknown>(stryMutAct_9fa48("585") ? `` : (stryCov_9fa48("585"), `/v1/early-invitations/${id}/accept`), stryMutAct_9fa48("586") ? {} : (stryCov_9fa48("586"), {
    method: stryMutAct_9fa48("587") ? "" : (stryCov_9fa48("587"), 'POST')
  }))),
  decline: stryMutAct_9fa48("588") ? () => undefined : (stryCov_9fa48("588"), (id: string) => request<unknown>(stryMutAct_9fa48("589") ? `` : (stryCov_9fa48("589"), `/v1/early-invitations/${id}/decline`), stryMutAct_9fa48("590") ? {} : (stryCov_9fa48("590"), {
    method: stryMutAct_9fa48("591") ? "" : (stryCov_9fa48("591"), 'POST')
  })))
});
export interface CreatePrescriptionBody {
  appointmentId: string;
  notes?: string;
  followUpAfterDays?: number;
  followUpNotes?: string;
  items: PrescriptionItem[];
}
export interface UpdatePrescriptionBody {
  notes?: string;
  followUpAfterDays?: number;
  followUpNotes?: string;
  items: PrescriptionItem[];
}
export const prescriptionsApi = stryMutAct_9fa48("592") ? {} : (stryCov_9fa48("592"), {
  create: stryMutAct_9fa48("593") ? () => undefined : (stryCov_9fa48("593"), (body: CreatePrescriptionBody): Promise<Prescription> => request<Prescription>(stryMutAct_9fa48("594") ? "" : (stryCov_9fa48("594"), '/v1/prescriptions'), stryMutAct_9fa48("595") ? {} : (stryCov_9fa48("595"), {
    method: stryMutAct_9fa48("596") ? "" : (stryCov_9fa48("596"), 'POST'),
    body: JSON.stringify(body)
  }))),
  update: stryMutAct_9fa48("597") ? () => undefined : (stryCov_9fa48("597"), (id: string, body: UpdatePrescriptionBody): Promise<Prescription> => request<Prescription>(stryMutAct_9fa48("598") ? `` : (stryCov_9fa48("598"), `/v1/prescriptions/${id}`), stryMutAct_9fa48("599") ? {} : (stryCov_9fa48("599"), {
    method: stryMutAct_9fa48("600") ? "" : (stryCov_9fa48("600"), 'PUT'),
    body: JSON.stringify(body)
  }))),
  sign: stryMutAct_9fa48("601") ? () => undefined : (stryCov_9fa48("601"), (id: string): Promise<Prescription> => request<Prescription>(stryMutAct_9fa48("602") ? `` : (stryCov_9fa48("602"), `/v1/prescriptions/${id}/sign`), stryMutAct_9fa48("603") ? {} : (stryCov_9fa48("603"), {
    method: stryMutAct_9fa48("604") ? "" : (stryCov_9fa48("604"), 'POST')
  }))),
  voidRx: stryMutAct_9fa48("605") ? () => undefined : (stryCov_9fa48("605"), (id: string, reason: string): Promise<Prescription> => request<Prescription>(stryMutAct_9fa48("606") ? `` : (stryCov_9fa48("606"), `/v1/prescriptions/${id}/void`), stryMutAct_9fa48("607") ? {} : (stryCov_9fa48("607"), {
    method: stryMutAct_9fa48("608") ? "" : (stryCov_9fa48("608"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("609") ? {} : (stryCov_9fa48("609"), {
      reason
    }))
  }))),
  deleteDraft: stryMutAct_9fa48("610") ? () => undefined : (stryCov_9fa48("610"), (id: string): Promise<Prescription> => request<Prescription>(stryMutAct_9fa48("611") ? `` : (stryCov_9fa48("611"), `/v1/prescriptions/${id}`), stryMutAct_9fa48("612") ? {} : (stryCov_9fa48("612"), {
    method: stryMutAct_9fa48("613") ? "" : (stryCov_9fa48("613"), 'DELETE')
  }))),
  mine: stryMutAct_9fa48("614") ? () => undefined : (stryCov_9fa48("614"), (): Promise<Prescription[]> => request<Prescription[]>(stryMutAct_9fa48("615") ? "" : (stryCov_9fa48("615"), '/v1/prescriptions/me'))),
  listForAppointment: stryMutAct_9fa48("616") ? () => undefined : (stryCov_9fa48("616"), (appointmentId: string): Promise<Prescription[]> => request<Prescription[]>(stryMutAct_9fa48("617") ? `` : (stryCov_9fa48("617"), `/v1/prescriptions?appointmentId=${appointmentId}`))),
  get: stryMutAct_9fa48("618") ? () => undefined : (stryCov_9fa48("618"), (id: string): Promise<Prescription> => request<Prescription>(stryMutAct_9fa48("619") ? `` : (stryCov_9fa48("619"), `/v1/prescriptions/${id}`))),
  pdfUrl: stryMutAct_9fa48("620") ? () => undefined : (stryCov_9fa48("620"), (id: string): string => stryMutAct_9fa48("621") ? `` : (stryCov_9fa48("621"), `/api/v1/prescriptions/${id}/pdf`))
});

// ---------- Doctor's own profile + schedule ----------

export const doctorProfileApi = stryMutAct_9fa48("622") ? {} : (stryCov_9fa48("622"), {
  me: stryMutAct_9fa48("623") ? () => undefined : (stryCov_9fa48("623"), (): Promise<DoctorMe> => request<DoctorMe>(stryMutAct_9fa48("624") ? "" : (stryCov_9fa48("624"), '/v1/doctors/me'))),
  update: stryMutAct_9fa48("625") ? () => undefined : (stryCov_9fa48("625"), (body: {
    fullName?: string;
    specialty?: string;
    hospitalName?: string;
    hospitalId?: string;
    registrationNumber?: string;
    yearsExperience?: number;
    consultationFee?: number;
    languages?: string;
    bio?: string;
    avatarUrl?: string;
  }): Promise<DoctorMe> => request<DoctorMe>(stryMutAct_9fa48("626") ? "" : (stryCov_9fa48("626"), '/v1/doctors/me'), stryMutAct_9fa48("627") ? {} : (stryCov_9fa48("627"), {
    method: stryMutAct_9fa48("628") ? "" : (stryCov_9fa48("628"), 'PUT'),
    body: JSON.stringify(body)
  }))),
  resubmit: stryMutAct_9fa48("629") ? () => undefined : (stryCov_9fa48("629"), (): Promise<DoctorMe> => request<DoctorMe>(stryMutAct_9fa48("630") ? "" : (stryCov_9fa48("630"), '/v1/doctors/me/resubmit'), stryMutAct_9fa48("631") ? {} : (stryCov_9fa48("631"), {
    method: stryMutAct_9fa48("632") ? "" : (stryCov_9fa48("632"), 'POST')
  }))),
  replaceSchedule: stryMutAct_9fa48("633") ? () => undefined : (stryCov_9fa48("633"), (templates: Omit<ScheduleTemplate, 'id'>[]): Promise<DoctorMe> => request<DoctorMe>(stryMutAct_9fa48("634") ? "" : (stryCov_9fa48("634"), '/v1/doctors/me/schedule'), stryMutAct_9fa48("635") ? {} : (stryCov_9fa48("635"), {
    method: stryMutAct_9fa48("636") ? "" : (stryCov_9fa48("636"), 'PUT'),
    body: JSON.stringify(stryMutAct_9fa48("637") ? {} : (stryCov_9fa48("637"), {
      templates
    }))
  }))),
  addSlot: stryMutAct_9fa48("638") ? () => undefined : (stryCov_9fa48("638"), (slotAt: string): Promise<Slot> => request<Slot>(stryMutAct_9fa48("639") ? "" : (stryCov_9fa48("639"), '/v1/doctors/me/slots'), stryMutAct_9fa48("640") ? {} : (stryCov_9fa48("640"), {
    method: stryMutAct_9fa48("641") ? "" : (stryCov_9fa48("641"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("642") ? {} : (stryCov_9fa48("642"), {
      slotAt
    }))
  }))),
  deleteSlot: stryMutAct_9fa48("643") ? () => undefined : (stryCov_9fa48("643"), (slotId: string): Promise<void> => request<void>(stryMutAct_9fa48("644") ? `` : (stryCov_9fa48("644"), `/v1/doctors/me/slots/${slotId}`), stryMutAct_9fa48("645") ? {} : (stryCov_9fa48("645"), {
    method: stryMutAct_9fa48("646") ? "" : (stryCov_9fa48("646"), 'DELETE')
  }))),
  listLeaves: stryMutAct_9fa48("647") ? () => undefined : (stryCov_9fa48("647"), (): Promise<DoctorLeave[]> => request<DoctorLeave[]>(stryMutAct_9fa48("648") ? "" : (stryCov_9fa48("648"), '/v1/doctors/me/leaves'))),
  createLeave: stryMutAct_9fa48("649") ? () => undefined : (stryCov_9fa48("649"), (body: CreateDoctorLeaveRequest): Promise<DoctorLeave> => request<DoctorLeave>(stryMutAct_9fa48("650") ? "" : (stryCov_9fa48("650"), '/v1/doctors/me/leaves'), stryMutAct_9fa48("651") ? {} : (stryCov_9fa48("651"), {
    method: stryMutAct_9fa48("652") ? "" : (stryCov_9fa48("652"), 'POST'),
    body: JSON.stringify(body)
  }))),
  deleteLeave: stryMutAct_9fa48("653") ? () => undefined : (stryCov_9fa48("653"), (leaveId: string): Promise<void> => request<void>(stryMutAct_9fa48("654") ? `` : (stryCov_9fa48("654"), `/v1/doctors/me/leaves/${leaveId}`), stryMutAct_9fa48("655") ? {} : (stryCov_9fa48("655"), {
    method: stryMutAct_9fa48("656") ? "" : (stryCov_9fa48("656"), 'DELETE')
  })))
});

// ---------- Admin — doctor verification ----------

// ---------- Pharmacy orders ----------

export const pharmacyApi = stryMutAct_9fa48("657") ? {} : (stryCov_9fa48("657"), {
  listByStatus: stryMutAct_9fa48("658") ? () => undefined : (stryCov_9fa48("658"), (status: PharmacyOrderStatus = stryMutAct_9fa48("659") ? "" : (stryCov_9fa48("659"), 'NEW')): Promise<PharmacyOrder[]> => request<PharmacyOrder[]>(stryMutAct_9fa48("660") ? `` : (stryCov_9fa48("660"), `/v1/pharmacy/orders?status=${status}`))),
  get: stryMutAct_9fa48("661") ? () => undefined : (stryCov_9fa48("661"), (id: string): Promise<PharmacyOrder> => request<PharmacyOrder>(stryMutAct_9fa48("662") ? `` : (stryCov_9fa48("662"), `/v1/pharmacy/orders/${id}`))),
  dispense: stryMutAct_9fa48("663") ? () => undefined : (stryCov_9fa48("663"), (id: string): Promise<PharmacyOrder> => request<PharmacyOrder>(stryMutAct_9fa48("664") ? `` : (stryCov_9fa48("664"), `/v1/pharmacy/orders/${id}/dispense`), stryMutAct_9fa48("665") ? {} : (stryCov_9fa48("665"), {
    method: stryMutAct_9fa48("666") ? "" : (stryCov_9fa48("666"), 'POST')
  }))),
  pickup: stryMutAct_9fa48("667") ? () => undefined : (stryCov_9fa48("667"), (id: string): Promise<PharmacyOrder> => request<PharmacyOrder>(stryMutAct_9fa48("668") ? `` : (stryCov_9fa48("668"), `/v1/pharmacy/orders/${id}/pick-up`), stryMutAct_9fa48("669") ? {} : (stryCov_9fa48("669"), {
    method: stryMutAct_9fa48("670") ? "" : (stryCov_9fa48("670"), 'POST')
  }))),
  cancel: stryMutAct_9fa48("671") ? () => undefined : (stryCov_9fa48("671"), (id: string, reason?: string): Promise<PharmacyOrder> => request<PharmacyOrder>(stryMutAct_9fa48("672") ? `` : (stryCov_9fa48("672"), `/v1/pharmacy/orders/${id}/cancel`), stryMutAct_9fa48("673") ? {} : (stryCov_9fa48("673"), {
    method: stryMutAct_9fa48("674") ? "" : (stryCov_9fa48("674"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("675") ? {} : (stryCov_9fa48("675"), {
      reason: stryMutAct_9fa48("676") ? reason && null : (stryCov_9fa48("676"), reason ?? null)
    }))
  })))
});
export const patientOrdersApi = stryMutAct_9fa48("677") ? {} : (stryCov_9fa48("677"), {
  listMine: stryMutAct_9fa48("678") ? () => undefined : (stryCov_9fa48("678"), (): Promise<PharmacyOrder[]> => request<PharmacyOrder[]>(stryMutAct_9fa48("679") ? "" : (stryCov_9fa48("679"), '/v1/me/orders'))),
  create: stryMutAct_9fa48("680") ? () => undefined : (stryCov_9fa48("680"), (prescriptionId: string): Promise<PharmacyOrder> => request<PharmacyOrder>(stryMutAct_9fa48("681") ? "" : (stryCov_9fa48("681"), '/v1/me/orders'), stryMutAct_9fa48("682") ? {} : (stryCov_9fa48("682"), {
    method: stryMutAct_9fa48("683") ? "" : (stryCov_9fa48("683"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("684") ? {} : (stryCov_9fa48("684"), {
      prescriptionId
    }))
  }))),
  cancel: stryMutAct_9fa48("685") ? () => undefined : (stryCov_9fa48("685"), (orderId: string, reason?: string): Promise<PharmacyOrder> => request<PharmacyOrder>(stryMutAct_9fa48("686") ? `` : (stryCov_9fa48("686"), `/v1/me/orders/${orderId}/cancel`), stryMutAct_9fa48("687") ? {} : (stryCov_9fa48("687"), {
    method: stryMutAct_9fa48("688") ? "" : (stryCov_9fa48("688"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("689") ? {} : (stryCov_9fa48("689"), {
      reason: stryMutAct_9fa48("690") ? reason && null : (stryCov_9fa48("690"), reason ?? null)
    }))
  })))
});
export const adminDoctorsApi = stryMutAct_9fa48("691") ? {} : (stryCov_9fa48("691"), {
  list: (status?: DoctorStatus | 'ALL'): Promise<DoctorMe[]> => {
    if (stryMutAct_9fa48("692")) {
      {}
    } else {
      stryCov_9fa48("692");
      const query = (stryMutAct_9fa48("695") ? status || status !== 'ALL' : stryMutAct_9fa48("694") ? false : stryMutAct_9fa48("693") ? true : (stryCov_9fa48("693", "694", "695"), status && (stryMutAct_9fa48("697") ? status === 'ALL' : stryMutAct_9fa48("696") ? true : (stryCov_9fa48("696", "697"), status !== (stryMutAct_9fa48("698") ? "" : (stryCov_9fa48("698"), 'ALL')))))) ? stryMutAct_9fa48("699") ? `` : (stryCov_9fa48("699"), `?status=${status}`) : stryMutAct_9fa48("700") ? "Stryker was here!" : (stryCov_9fa48("700"), '');
      return request<DoctorMe[]>(stryMutAct_9fa48("701") ? `` : (stryCov_9fa48("701"), `/v1/admin/doctors${query}`));
    }
  },
  approve: stryMutAct_9fa48("702") ? () => undefined : (stryCov_9fa48("702"), (id: string): Promise<DoctorMe> => request<DoctorMe>(stryMutAct_9fa48("703") ? `` : (stryCov_9fa48("703"), `/v1/admin/doctors/${id}/approve`), stryMutAct_9fa48("704") ? {} : (stryCov_9fa48("704"), {
    method: stryMutAct_9fa48("705") ? "" : (stryCov_9fa48("705"), 'POST')
  }))),
  reject: stryMutAct_9fa48("706") ? () => undefined : (stryCov_9fa48("706"), (id: string, reason: string): Promise<DoctorMe> => request<DoctorMe>(stryMutAct_9fa48("707") ? `` : (stryCov_9fa48("707"), `/v1/admin/doctors/${id}/reject`), stryMutAct_9fa48("708") ? {} : (stryCov_9fa48("708"), {
    method: stryMutAct_9fa48("709") ? "" : (stryCov_9fa48("709"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("710") ? {} : (stryCov_9fa48("710"), {
      reason
    }))
  }))),
  suspend: stryMutAct_9fa48("711") ? () => undefined : (stryCov_9fa48("711"), (id: string, reason: string): Promise<DoctorMe> => request<DoctorMe>(stryMutAct_9fa48("712") ? `` : (stryCov_9fa48("712"), `/v1/admin/doctors/${id}/suspend`), stryMutAct_9fa48("713") ? {} : (stryCov_9fa48("713"), {
    method: stryMutAct_9fa48("714") ? "" : (stryCov_9fa48("714"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("715") ? {} : (stryCov_9fa48("715"), {
      reason
    }))
  }))),
  reinstate: stryMutAct_9fa48("716") ? () => undefined : (stryCov_9fa48("716"), (id: string): Promise<DoctorMe> => request<DoctorMe>(stryMutAct_9fa48("717") ? `` : (stryCov_9fa48("717"), `/v1/admin/doctors/${id}/reinstate`), stryMutAct_9fa48("718") ? {} : (stryCov_9fa48("718"), {
    method: stryMutAct_9fa48("719") ? "" : (stryCov_9fa48("719"), 'POST')
  })))
});

// ---------- Admin — Platform Dashboard & Finance Operations ----------

async function downloadCsv(path: string, fallbackFilename: string): Promise<void> {
  if (stryMutAct_9fa48("720")) {
    {}
  } else {
    stryCov_9fa48("720");
    const token = localStorage.getItem(stryMutAct_9fa48("721") ? "" : (stryCov_9fa48("721"), 'pulsecare_token'));
    const res = await fetch(stryMutAct_9fa48("722") ? `` : (stryCov_9fa48("722"), `${API_BASE}${path}`), stryMutAct_9fa48("723") ? {} : (stryCov_9fa48("723"), {
      headers: stryMutAct_9fa48("724") ? {} : (stryCov_9fa48("724"), {
        ...(token ? stryMutAct_9fa48("725") ? {} : (stryCov_9fa48("725"), {
          Authorization: stryMutAct_9fa48("726") ? `` : (stryCov_9fa48("726"), `Bearer ${token}`)
        }) : {})
      })
    }));
    if (stryMutAct_9fa48("729") ? false : stryMutAct_9fa48("728") ? true : stryMutAct_9fa48("727") ? res.ok : (stryCov_9fa48("727", "728", "729"), !res.ok)) {
      if (stryMutAct_9fa48("730")) {
        {}
      } else {
        stryCov_9fa48("730");
        let message = stryMutAct_9fa48("731") ? "" : (stryCov_9fa48("731"), 'CSV export failed');
        try {
          if (stryMutAct_9fa48("732")) {
            {}
          } else {
            stryCov_9fa48("732");
            const body = await res.json();
            if (stryMutAct_9fa48("735") ? body.message : stryMutAct_9fa48("734") ? false : stryMutAct_9fa48("733") ? true : (stryCov_9fa48("733", "734", "735"), body?.message)) message = body.message;
          }
        } catch {
          // ignore non-JSON body
        }
        if (stryMutAct_9fa48("736")) {
          ;
        } else {
          stryCov_9fa48("736");
          throw new Error(message);
        }
      }
    }
    const blob = await res.blob();
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement(stryMutAct_9fa48("737") ? "" : (stryCov_9fa48("737"), 'a'));
    a.href = url;
    a.download = fallbackFilename;
    if (stryMutAct_9fa48("738")) {
      ;
    } else {
      stryCov_9fa48("738");
      document.body.appendChild(a);
    }
    if (stryMutAct_9fa48("739")) {
      ;
    } else {
      stryCov_9fa48("739");
      a.click();
    }
    if (stryMutAct_9fa48("740")) {
      ;
    } else {
      stryCov_9fa48("740");
      window.URL.revokeObjectURL(url);
    }
    if (stryMutAct_9fa48("741")) {
      ;
    } else {
      stryCov_9fa48("741");
      document.body.removeChild(a);
    }
  }
}
export const adminApi = stryMutAct_9fa48("742") ? {} : (stryCov_9fa48("742"), {
  getOverview: stryMutAct_9fa48("743") ? () => undefined : (stryCov_9fa48("743"), (): Promise<AdminOverviewData> => request<AdminOverviewData>(stryMutAct_9fa48("744") ? "" : (stryCov_9fa48("744"), '/v1/admin/overview'))),
  getAnalytics: stryMutAct_9fa48("745") ? () => undefined : (stryCov_9fa48("745"), (months: number = 6): Promise<AdminAnalyticsData> => request<AdminAnalyticsData>(stryMutAct_9fa48("746") ? `` : (stryCov_9fa48("746"), `/v1/admin/analytics?months=${months}`))),
  getAppointments: stryMutAct_9fa48("747") ? () => undefined : (stryCov_9fa48("747"), (): Promise<AdminAppointmentItem[]> => request<AdminAppointmentItem[]>(stryMutAct_9fa48("748") ? "" : (stryCov_9fa48("748"), '/v1/admin/appointments'))),
  getPayments: stryMutAct_9fa48("749") ? () => undefined : (stryCov_9fa48("749"), (): Promise<AdminPaymentItem[]> => request<AdminPaymentItem[]>(stryMutAct_9fa48("750") ? "" : (stryCov_9fa48("750"), '/v1/admin/payments'))),
  exportAppointmentsCsv: (params?: {
    from?: string;
    to?: string;
    status?: string;
  }): Promise<void> => {
    if (stryMutAct_9fa48("751")) {
      {}
    } else {
      stryCov_9fa48("751");
      const qs = new URLSearchParams();
      if (stryMutAct_9fa48("754") ? params.from : stryMutAct_9fa48("753") ? false : stryMutAct_9fa48("752") ? true : (stryCov_9fa48("752", "753", "754"), params?.from)) qs.set(stryMutAct_9fa48("756") ? "" : (stryCov_9fa48("756"), 'from'), params.from);
      if (stryMutAct_9fa48("759") ? params.to : stryMutAct_9fa48("758") ? false : stryMutAct_9fa48("757") ? true : (stryCov_9fa48("757", "758", "759"), params?.to)) qs.set(stryMutAct_9fa48("761") ? "" : (stryCov_9fa48("761"), 'to'), params.to);
      if (stryMutAct_9fa48("764") ? params?.status || params.status !== 'ALL' : stryMutAct_9fa48("763") ? false : stryMutAct_9fa48("762") ? true : (stryCov_9fa48("762", "763", "764"), (stryMutAct_9fa48("765") ? params.status : (stryCov_9fa48("765"), params?.status)) && (stryMutAct_9fa48("767") ? params.status === 'ALL' : stryMutAct_9fa48("766") ? true : (stryCov_9fa48("766", "767"), params.status !== (stryMutAct_9fa48("768") ? "" : (stryCov_9fa48("768"), 'ALL')))))) qs.set(stryMutAct_9fa48("770") ? "" : (stryCov_9fa48("770"), 'status'), params.status);
      const suffix = qs.toString() ? stryMutAct_9fa48("771") ? `` : (stryCov_9fa48("771"), `?${qs.toString()}`) : stryMutAct_9fa48("772") ? "Stryker was here!" : (stryCov_9fa48("772"), '');
      const dateTag = stryMutAct_9fa48("773") ? new Date().toISOString() : (stryCov_9fa48("773"), new Date().toISOString().slice(0, 10));
      return downloadCsv(stryMutAct_9fa48("774") ? `` : (stryCov_9fa48("774"), `/v1/admin/exports/appointments.csv${suffix}`), stryMutAct_9fa48("775") ? `` : (stryCov_9fa48("775"), `pulsecare-appointments-${dateTag}.csv`));
    }
  },
  exportTransactionsCsv: (params?: {
    from?: string;
    to?: string;
    status?: string;
  }): Promise<void> => {
    if (stryMutAct_9fa48("776")) {
      {}
    } else {
      stryCov_9fa48("776");
      const qs = new URLSearchParams();
      if (stryMutAct_9fa48("779") ? params.from : stryMutAct_9fa48("778") ? false : stryMutAct_9fa48("777") ? true : (stryCov_9fa48("777", "778", "779"), params?.from)) qs.set(stryMutAct_9fa48("781") ? "" : (stryCov_9fa48("781"), 'from'), params.from);
      if (stryMutAct_9fa48("784") ? params.to : stryMutAct_9fa48("783") ? false : stryMutAct_9fa48("782") ? true : (stryCov_9fa48("782", "783", "784"), params?.to)) qs.set(stryMutAct_9fa48("786") ? "" : (stryCov_9fa48("786"), 'to'), params.to);
      if (stryMutAct_9fa48("789") ? params?.status || params.status !== 'ALL' : stryMutAct_9fa48("788") ? false : stryMutAct_9fa48("787") ? true : (stryCov_9fa48("787", "788", "789"), (stryMutAct_9fa48("790") ? params.status : (stryCov_9fa48("790"), params?.status)) && (stryMutAct_9fa48("792") ? params.status === 'ALL' : stryMutAct_9fa48("791") ? true : (stryCov_9fa48("791", "792"), params.status !== (stryMutAct_9fa48("793") ? "" : (stryCov_9fa48("793"), 'ALL')))))) qs.set(stryMutAct_9fa48("795") ? "" : (stryCov_9fa48("795"), 'status'), params.status);
      const suffix = qs.toString() ? stryMutAct_9fa48("796") ? `` : (stryCov_9fa48("796"), `?${qs.toString()}`) : stryMutAct_9fa48("797") ? "Stryker was here!" : (stryCov_9fa48("797"), '');
      const dateTag = stryMutAct_9fa48("798") ? new Date().toISOString() : (stryCov_9fa48("798"), new Date().toISOString().slice(0, 10));
      return downloadCsv(stryMutAct_9fa48("799") ? `` : (stryCov_9fa48("799"), `/v1/admin/exports/transactions.csv${suffix}`), stryMutAct_9fa48("800") ? `` : (stryCov_9fa48("800"), `pulsecare-transactions-${dateTag}.csv`));
    }
  }
});

// ---------- Files & Medical Attachments ----------

export const filesApi = stryMutAct_9fa48("801") ? {} : (stryCov_9fa48("801"), {
  upload: async (file: File, category: AttachmentCategory | string = stryMutAct_9fa48("802") ? "" : (stryCov_9fa48("802"), 'OTHER'), assessmentId?: string, appointmentId?: string): Promise<Attachment> => {
    if (stryMutAct_9fa48("803")) {
      {}
    } else {
      stryCov_9fa48("803");
      const formData = new FormData();
      formData.append(stryMutAct_9fa48("805") ? "" : (stryCov_9fa48("805"), 'file'), file);
      formData.append(stryMutAct_9fa48("807") ? "" : (stryCov_9fa48("807"), 'category'), category);
      if (stryMutAct_9fa48("809") ? false : stryMutAct_9fa48("808") ? true : (stryCov_9fa48("808", "809"), assessmentId)) formData.append(stryMutAct_9fa48("811") ? "" : (stryCov_9fa48("811"), 'assessmentId'), assessmentId);
      if (stryMutAct_9fa48("813") ? false : stryMutAct_9fa48("812") ? true : (stryCov_9fa48("812", "813"), appointmentId)) formData.append(stryMutAct_9fa48("815") ? "" : (stryCov_9fa48("815"), 'appointmentId'), appointmentId);
      const token = localStorage.getItem(stryMutAct_9fa48("816") ? "" : (stryCov_9fa48("816"), 'pulsecare_token'));
      const headers: Record<string, string> = {};
      if (stryMutAct_9fa48("818") ? false : stryMutAct_9fa48("817") ? true : (stryCov_9fa48("817", "818"), token)) headers[stryMutAct_9fa48("819") ? "" : (stryCov_9fa48("819"), 'Authorization')] = stryMutAct_9fa48("820") ? `` : (stryCov_9fa48("820"), `Bearer ${token}`);
      const res = await fetch(stryMutAct_9fa48("821") ? `` : (stryCov_9fa48("821"), `${API_BASE}/v1/files/upload`), stryMutAct_9fa48("822") ? {} : (stryCov_9fa48("822"), {
        method: stryMutAct_9fa48("823") ? "" : (stryCov_9fa48("823"), 'POST'),
        headers,
        body: formData
      }));
      if (stryMutAct_9fa48("826") ? false : stryMutAct_9fa48("825") ? true : stryMutAct_9fa48("824") ? res.ok : (stryCov_9fa48("824", "825", "826"), !res.ok)) {
        if (stryMutAct_9fa48("827")) {
          {}
        } else {
          stryCov_9fa48("827");
          let errMsg = stryMutAct_9fa48("828") ? "" : (stryCov_9fa48("828"), 'File upload failed');
          try {
            if (stryMutAct_9fa48("829")) {
              {}
            } else {
              stryCov_9fa48("829");
              const j = await res.json();
              if (stryMutAct_9fa48("831") ? false : stryMutAct_9fa48("830") ? true : (stryCov_9fa48("830", "831"), j.message)) errMsg = j.message;
            }
          } catch {}
          if (stryMutAct_9fa48("832")) {
            ;
          } else {
            stryCov_9fa48("832");
            throw new Error(errMsg);
          }
        }
      }
      const json = await res.json();
      return json.data as Attachment;
    }
  },
  myAttachments: stryMutAct_9fa48("833") ? () => undefined : (stryCov_9fa48("833"), (): Promise<Attachment[]> => request<Attachment[]>(stryMutAct_9fa48("834") ? "" : (stryCov_9fa48("834"), '/v1/files/my'))),
  getPatientAttachments: stryMutAct_9fa48("835") ? () => undefined : (stryCov_9fa48("835"), (patientId: string): Promise<Attachment[]> => request<Attachment[]>(stryMutAct_9fa48("836") ? `` : (stryCov_9fa48("836"), `/v1/files/patient/${patientId}`))),
  deleteAttachment: stryMutAct_9fa48("837") ? () => undefined : (stryCov_9fa48("837"), (id: string): Promise<void> => request<void>(stryMutAct_9fa48("838") ? `` : (stryCov_9fa48("838"), `/v1/files/${id}`), stryMutAct_9fa48("839") ? {} : (stryCov_9fa48("839"), {
    method: stryMutAct_9fa48("840") ? "" : (stryCov_9fa48("840"), 'DELETE')
  })))
});

// ---------- Doctor Reviews & Ratings ----------

export interface CreateReviewBody {
  rating: number;
  comment?: string;
  tags?: string;
  isAnonymous?: boolean;
}
export const reviewsApi = stryMutAct_9fa48("841") ? {} : (stryCov_9fa48("841"), {
  submit: stryMutAct_9fa48("842") ? () => undefined : (stryCov_9fa48("842"), (appointmentId: string, body: CreateReviewBody): Promise<DoctorReview> => request<DoctorReview>(stryMutAct_9fa48("843") ? `` : (stryCov_9fa48("843"), `/v1/appointments/${appointmentId}/review`), stryMutAct_9fa48("844") ? {} : (stryCov_9fa48("844"), {
    method: stryMutAct_9fa48("845") ? "" : (stryCov_9fa48("845"), 'POST'),
    body: JSON.stringify(body)
  }))),
  getForAppointment: stryMutAct_9fa48("846") ? () => undefined : (stryCov_9fa48("846"), (appointmentId: string): Promise<DoctorReview | null> => request<DoctorReview | null>(stryMutAct_9fa48("847") ? `` : (stryCov_9fa48("847"), `/v1/appointments/${appointmentId}/review`))),
  getForDoctor: stryMutAct_9fa48("848") ? () => undefined : (stryCov_9fa48("848"), (doctorId: string): Promise<DoctorReview[]> => request<DoctorReview[]>(stryMutAct_9fa48("849") ? `` : (stryCov_9fa48("849"), `/v1/reviews/doctors/${doctorId}`))),
  landing: stryMutAct_9fa48("850") ? () => undefined : (stryCov_9fa48("850"), (limit: number = 6): Promise<DoctorReview[]> => request<DoctorReview[]>(stryMutAct_9fa48("851") ? `` : (stryCov_9fa48("851"), `/v1/reviews/landing?limit=${limit}`)))
});

// ---------- Privacy & Compliance (GDPR / HIPAA) ----------

export const complianceApi = stryMutAct_9fa48("852") ? {} : (stryCov_9fa48("852"), {
  exportData: async (): Promise<void> => {
    if (stryMutAct_9fa48("853")) {
      {}
    } else {
      stryCov_9fa48("853");
      const token = localStorage.getItem(stryMutAct_9fa48("854") ? "" : (stryCov_9fa48("854"), 'pulsecare_token'));
      const res = await fetch(stryMutAct_9fa48("855") ? `` : (stryCov_9fa48("855"), `${API_BASE}/v1/compliance/export`), stryMutAct_9fa48("856") ? {} : (stryCov_9fa48("856"), {
        headers: stryMutAct_9fa48("857") ? {} : (stryCov_9fa48("857"), {
          ...(token ? stryMutAct_9fa48("858") ? {} : (stryCov_9fa48("858"), {
            Authorization: stryMutAct_9fa48("859") ? `` : (stryCov_9fa48("859"), `Bearer ${token}`)
          }) : {})
        })
      }));
      if (stryMutAct_9fa48("862") ? false : stryMutAct_9fa48("861") ? true : stryMutAct_9fa48("860") ? res.ok : (stryCov_9fa48("860", "861", "862"), !res.ok)) throw new Error(stryMutAct_9fa48("864") ? "" : (stryCov_9fa48("864"), 'Data export failed'));
      const blob = await res.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement(stryMutAct_9fa48("865") ? "" : (stryCov_9fa48("865"), 'a'));
      a.href = url;
      a.download = stryMutAct_9fa48("866") ? `` : (stryCov_9fa48("866"), `pulsecare-health-data-export-${stryMutAct_9fa48("867") ? new Date().toISOString() : (stryCov_9fa48("867"), new Date().toISOString().slice(0, 10))}.json`);
      if (stryMutAct_9fa48("868")) {
        ;
      } else {
        stryCov_9fa48("868");
        document.body.appendChild(a);
      }
      if (stryMutAct_9fa48("869")) {
        ;
      } else {
        stryCov_9fa48("869");
        a.click();
      }
      if (stryMutAct_9fa48("870")) {
        ;
      } else {
        stryCov_9fa48("870");
        window.URL.revokeObjectURL(url);
      }
      if (stryMutAct_9fa48("871")) {
        ;
      } else {
        stryCov_9fa48("871");
        document.body.removeChild(a);
      }
    }
  },
  deleteAccount: stryMutAct_9fa48("872") ? () => undefined : (stryCov_9fa48("872"), (): Promise<string> => request<string>(stryMutAct_9fa48("873") ? "" : (stryCov_9fa48("873"), '/v1/compliance/account'), stryMutAct_9fa48("874") ? {} : (stryCov_9fa48("874"), {
    method: stryMutAct_9fa48("875") ? "" : (stryCov_9fa48("875"), 'DELETE')
  })))
});

// ---------- Video Consultations & WebRTC Signaling ----------

export const consultationsApi = stryMutAct_9fa48("876") ? {} : (stryCov_9fa48("876"), {
  getSession: stryMutAct_9fa48("877") ? () => undefined : (stryCov_9fa48("877"), (appointmentId: string): Promise<ConsultationSession> => request<ConsultationSession>(stryMutAct_9fa48("878") ? `` : (stryCov_9fa48("878"), `/v1/consultations/appointments/${appointmentId}`))),
  start: stryMutAct_9fa48("879") ? () => undefined : (stryCov_9fa48("879"), (appointmentId: string): Promise<ConsultationSession> => request<ConsultationSession>(stryMutAct_9fa48("880") ? `` : (stryCov_9fa48("880"), `/v1/consultations/appointments/${appointmentId}/start`), stryMutAct_9fa48("881") ? {} : (stryCov_9fa48("881"), {
    method: stryMutAct_9fa48("882") ? "" : (stryCov_9fa48("882"), 'POST')
  }))),
  end: stryMutAct_9fa48("883") ? () => undefined : (stryCov_9fa48("883"), (appointmentId: string, data?: ConsultationEndRequest): Promise<ConsultationSession> => request<ConsultationSession>(stryMutAct_9fa48("884") ? `` : (stryCov_9fa48("884"), `/v1/consultations/appointments/${appointmentId}/end`), stryMutAct_9fa48("885") ? {} : (stryCov_9fa48("885"), {
    method: stryMutAct_9fa48("886") ? "" : (stryCov_9fa48("886"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("887") ? data && {} : (stryCov_9fa48("887"), data ?? {}))
  }))),
  sendSignal: stryMutAct_9fa48("888") ? () => undefined : (stryCov_9fa48("888"), (appointmentId: string, message: {
    type: string;
    payload: string;
  }): Promise<string> => request<string>(stryMutAct_9fa48("889") ? `` : (stryCov_9fa48("889"), `/v1/consultations/appointments/${appointmentId}/signal`), stryMutAct_9fa48("890") ? {} : (stryCov_9fa48("890"), {
    method: stryMutAct_9fa48("891") ? "" : (stryCov_9fa48("891"), 'POST'),
    body: JSON.stringify(message)
  }))),
  pollSignals: stryMutAct_9fa48("892") ? () => undefined : (stryCov_9fa48("892"), (appointmentId: string, since: number = 0): Promise<ConsultationSignalMessage[]> => request<ConsultationSignalMessage[]>(stryMutAct_9fa48("893") ? `` : (stryCov_9fa48("893"), `/v1/consultations/appointments/${appointmentId}/signals?since=${since}`))),
  getDialogue: stryMutAct_9fa48("894") ? () => undefined : (stryCov_9fa48("894"), (appointmentId: string): Promise<ConsultationSignalMessage[]> => request<ConsultationSignalMessage[]>(stryMutAct_9fa48("895") ? `` : (stryCov_9fa48("895"), `/v1/consultations/appointments/${appointmentId}/dialogue`)))
});

// ---------- AI Clinical Queue Advisor ----------

export const aiAdvisorApi = stryMutAct_9fa48("896") ? {} : (stryCov_9fa48("896"), {
  getQueueAdvice: async (payload: {
    doctor_name: string;
    queue: Array<{
      id: string;
      patient_id?: string;
      patient_name: string;
      chief_complaint?: string;
      urgency: string;
      confidence?: number;
      slot?: string;
      mode?: string;
    }>;
  }): Promise<QueueAdvisorResponse> => {
    if (stryMutAct_9fa48("897")) {
      {}
    } else {
      stryCov_9fa48("897");
      try {
        if (stryMutAct_9fa48("898")) {
          {}
        } else {
          stryCov_9fa48("898");
          const res = await fetch(stryMutAct_9fa48("899") ? "" : (stryCov_9fa48("899"), '/ai/queue-advisor'), stryMutAct_9fa48("900") ? {} : (stryCov_9fa48("900"), {
            method: stryMutAct_9fa48("901") ? "" : (stryCov_9fa48("901"), 'POST'),
            headers: stryMutAct_9fa48("902") ? {} : (stryCov_9fa48("902"), {
              'Content-Type': stryMutAct_9fa48("903") ? "" : (stryCov_9fa48("903"), 'application/json')
            }),
            body: JSON.stringify(payload)
          }));
          if (stryMutAct_9fa48("906") ? false : stryMutAct_9fa48("905") ? true : stryMutAct_9fa48("904") ? res.ok : (stryCov_9fa48("904", "905", "906"), !res.ok)) throw new Error(stryMutAct_9fa48("908") ? `` : (stryCov_9fa48("908"), `HTTP ${res.status}`));
          return await res.json();
        }
      } catch {
        if (stryMutAct_9fa48("909")) {
          {}
        } else {
          stryCov_9fa48("909");
          // Deterministic fallback if ai-service port is offline or not yet started
          const queue = stryMutAct_9fa48("912") ? payload.queue && [] : stryMutAct_9fa48("911") ? false : stryMutAct_9fa48("910") ? true : (stryCov_9fa48("910", "911", "912"), payload.queue || (stryMutAct_9fa48("913") ? ["Stryker was here"] : (stryCov_9fa48("913"), [])));
          const emgCount = stryMutAct_9fa48("914") ? queue.length : (stryCov_9fa48("914"), queue.filter(stryMutAct_9fa48("915") ? () => undefined : (stryCov_9fa48("915"), q => stryMutAct_9fa48("918") ? q.urgency === 'EMG' && q.urgency === 'EMERGENCY' : stryMutAct_9fa48("917") ? false : stryMutAct_9fa48("916") ? true : (stryCov_9fa48("916", "917", "918"), (stryMutAct_9fa48("920") ? q.urgency !== 'EMG' : stryMutAct_9fa48("919") ? false : (stryCov_9fa48("919", "920"), q.urgency === (stryMutAct_9fa48("921") ? "" : (stryCov_9fa48("921"), 'EMG')))) || (stryMutAct_9fa48("923") ? q.urgency !== 'EMERGENCY' : stryMutAct_9fa48("922") ? false : (stryCov_9fa48("922", "923"), q.urgency === (stryMutAct_9fa48("924") ? "" : (stryCov_9fa48("924"), 'EMERGENCY'))))))).length);
          const urgCount = stryMutAct_9fa48("925") ? queue.length : (stryCov_9fa48("925"), queue.filter(stryMutAct_9fa48("926") ? () => undefined : (stryCov_9fa48("926"), q => stryMutAct_9fa48("929") ? q.urgency === 'URG' && q.urgency === 'URGENT' : stryMutAct_9fa48("928") ? false : stryMutAct_9fa48("927") ? true : (stryCov_9fa48("927", "928", "929"), (stryMutAct_9fa48("931") ? q.urgency !== 'URG' : stryMutAct_9fa48("930") ? false : (stryCov_9fa48("930", "931"), q.urgency === (stryMutAct_9fa48("932") ? "" : (stryCov_9fa48("932"), 'URG')))) || (stryMutAct_9fa48("934") ? q.urgency !== 'URGENT' : stryMutAct_9fa48("933") ? false : (stryCov_9fa48("933", "934"), q.urgency === (stryMutAct_9fa48("935") ? "" : (stryCov_9fa48("935"), 'URGENT'))))))).length);
          const rtnCount = stryMutAct_9fa48("936") ? queue.length : (stryCov_9fa48("936"), queue.filter(stryMutAct_9fa48("937") ? () => undefined : (stryCov_9fa48("937"), q => stryMutAct_9fa48("940") ? q.urgency === 'RTN' && q.urgency === 'ROUTINE' : stryMutAct_9fa48("939") ? false : stryMutAct_9fa48("938") ? true : (stryCov_9fa48("938", "939", "940"), (stryMutAct_9fa48("942") ? q.urgency !== 'RTN' : stryMutAct_9fa48("941") ? false : (stryCov_9fa48("941", "942"), q.urgency === (stryMutAct_9fa48("943") ? "" : (stryCov_9fa48("943"), 'RTN')))) || (stryMutAct_9fa48("945") ? q.urgency !== 'ROUTINE' : stryMutAct_9fa48("944") ? false : (stryCov_9fa48("944", "945"), q.urgency === (stryMutAct_9fa48("946") ? "" : (stryCov_9fa48("946"), 'ROUTINE'))))))).length);
          const priorityOrder = stryMutAct_9fa48("947") ? [...queue] : (stryCov_9fa48("947"), (stryMutAct_9fa48("948") ? [] : (stryCov_9fa48("948"), [...queue])).sort((a, b) => {
            if (stryMutAct_9fa48("949")) {
              {}
            } else {
              stryCov_9fa48("949");
              const rank: Record<string, number> = stryMutAct_9fa48("950") ? {} : (stryCov_9fa48("950"), {
                EMG: 0,
                EMERGENCY: 0,
                URG: 1,
                URGENT: 1,
                RTN: 2,
                ROUTINE: 2
              });
              return stryMutAct_9fa48("951") ? (rank[a.urgency] ?? 2) + (rank[b.urgency] ?? 2) : (stryCov_9fa48("951"), (stryMutAct_9fa48("952") ? rank[a.urgency] && 2 : (stryCov_9fa48("952"), rank[a.urgency] ?? 2)) - (stryMutAct_9fa48("953") ? rank[b.urgency] && 2 : (stryCov_9fa48("953"), rank[b.urgency] ?? 2)));
            }
          }));
          const topEmg = priorityOrder.find(stryMutAct_9fa48("954") ? () => undefined : (stryCov_9fa48("954"), q => stryMutAct_9fa48("957") ? q.urgency === 'EMG' && q.urgency === 'EMERGENCY' : stryMutAct_9fa48("956") ? false : stryMutAct_9fa48("955") ? true : (stryCov_9fa48("955", "956", "957"), (stryMutAct_9fa48("959") ? q.urgency !== 'EMG' : stryMutAct_9fa48("958") ? false : (stryCov_9fa48("958", "959"), q.urgency === (stryMutAct_9fa48("960") ? "" : (stryCov_9fa48("960"), 'EMG')))) || (stryMutAct_9fa48("962") ? q.urgency !== 'EMERGENCY' : stryMutAct_9fa48("961") ? false : (stryCov_9fa48("961", "962"), q.urgency === (stryMutAct_9fa48("963") ? "" : (stryCov_9fa48("963"), 'EMERGENCY')))))));
          return stryMutAct_9fa48("964") ? {} : (stryCov_9fa48("964"), {
            overall_assessment: (stryMutAct_9fa48("968") ? emgCount <= 0 : stryMutAct_9fa48("967") ? emgCount >= 0 : stryMutAct_9fa48("966") ? false : stryMutAct_9fa48("965") ? true : (stryCov_9fa48("965", "966", "967", "968"), emgCount > 0)) ? stryMutAct_9fa48("969") ? `` : (stryCov_9fa48("969"), `High alert: ${emgCount} emergency and ${urgCount} urgent case(s) detected in current queue.`) : (stryMutAct_9fa48("973") ? urgCount <= 0 : stryMutAct_9fa48("972") ? urgCount >= 0 : stryMutAct_9fa48("971") ? false : stryMutAct_9fa48("970") ? true : (stryCov_9fa48("970", "971", "972", "973"), urgCount > 0)) ? stryMutAct_9fa48("974") ? `` : (stryCov_9fa48("974"), `Moderate triage workload: ${urgCount} urgent case(s) identified.`) : stryMutAct_9fa48("975") ? "" : (stryCov_9fa48("975"), 'Queue is clinically stable. All patients are routine reviews.'),
            priority_recommendation: topEmg ? stryMutAct_9fa48("976") ? `` : (stryCov_9fa48("976"), `Immediate evaluation recommended: Prioritize ${topEmg.patient_name} (${topEmg.patient_id}) presenting with '${topEmg.chief_complaint}'.`) : (stryMutAct_9fa48("980") ? urgCount <= 0 : stryMutAct_9fa48("979") ? urgCount >= 0 : stryMutAct_9fa48("978") ? false : stryMutAct_9fa48("977") ? true : (stryCov_9fa48("977", "978", "979", "980"), urgCount > 0)) ? stryMutAct_9fa48("981") ? `` : (stryCov_9fa48("981"), `Attend to urgent patient ${stryMutAct_9fa48("982") ? priorityOrder[0].patient_name : (stryCov_9fa48("982"), priorityOrder[0]?.patient_name)} before routine appointments.`) : stryMutAct_9fa48("983") ? "" : (stryCov_9fa48("983"), 'Follow standard slot timetable. No emergency escalations detected.'),
            suggested_order_ids: priorityOrder.map(stryMutAct_9fa48("984") ? () => undefined : (stryCov_9fa48("984"), q => q.id)),
            emergency_count: emgCount,
            urgent_count: urgCount,
            routine_count: rtnCount,
            clinical_alerts: topEmg ? stryMutAct_9fa48("985") ? [] : (stryCov_9fa48("985"), [stryMutAct_9fa48("986") ? `` : (stryCov_9fa48("986"), `🚨 Immediate Emergency: ${topEmg.patient_name} - ${topEmg.chief_complaint}`)]) : stryMutAct_9fa48("987") ? ["Stryker was here"] : (stryCov_9fa48("987"), [])
          });
        }
      }
    }
  }
});

// ---------- Payments & Razorpay Gateway ----------

export interface CreatePaymentOrderBody {
  amountPaise: number;
  patientName?: string;
  patientEmail?: string;
  patientPhone?: string;
  doctorId?: string;
  patientId?: string;
  appointmentId?: string;
  slotTime?: string;
}
export interface CreatePaymentOrderResponse {
  paymentOrderId: string;
  razorpayOrderId: string;
  amountPaise: number;
  currency: string;
  keyId: string;
  receipt: string;
  status: string;
}
export interface VerifyPaymentBody {
  razorpayOrderId: string;
  razorpayPaymentId: string;
  razorpaySignature: string;
}
export interface VerifyPaymentResponse {
  status: string;
  razorpayOrderId: string;
  razorpayPaymentId: string;
  // DB id of the PaymentOrder, needed to satisfy the booking payment gate
  // when the order was auto-created inside verify (e.g. free-consultation,
  // Instant Pass) and not through the earlier createOrder call.
  paymentOrderId?: string;
}
export interface NotificationAuditLog {
  id: string;
  orderId: string;
  appointmentId?: string;
  channel: 'KAFKA' | 'EMAIL' | 'WHATSAPP' | 'DLQ' | 'REFUND';
  recipient?: string;
  status: 'QUEUED' | 'DISPATCHED' | 'DELIVERED' | 'FAILED' | 'DLQ_ROUTED' | 'PROCESSED';
  details?: string;
  retryCount: number;
  createdAt: string;
  completedAt?: string;
}
export type RefundTier = 'FULL_100' | 'PARTIAL_50' | 'PARTIAL_25' | 'NO_REFUND_0' | 'FREE_CONSULTATION';
export interface RefundPreviewResponse {
  appointmentId: string;
  doctorName?: string;
  slotAt: string;
  hoursRemaining: number;
  tier: RefundTier;
  refundPercentage: number;
  originalAmountPaise: number;
  refundAmountPaise: number;
  retentionAmountPaise: number;
  policyMessage: string;
  eligibleForRefund: boolean;
  canCancel: boolean;
  currentAppointmentStatus: string;
  paymentStatus: string;
  razorpayPaymentId?: string;
  simulatedNotice?: string;
}
export interface CancelAndRefundBody {
  reason?: string;
  simulatedHoursRemaining?: number;
}
export interface CancelAndRefundResponse {
  appointmentId: string;
  appointmentStatus: string;
  refundId?: string;
  razorpayPaymentId?: string;
  originalAmountPaise: number;
  refundAmountPaise: number;
  retentionAmountPaise: number;
  refundPercentage: number;
  tier: RefundTier;
  refundStatus: string;
  policyMessage: string;
  slotAt: string;
  cancelledAt: string;
  hoursRemaining: number;
}
export interface PaymentRefund {
  id: string;
  paymentOrderId?: string;
  appointmentId?: string;
  patientId: string;
  razorpayPaymentId?: string;
  razorpayRefundId?: string;
  originalAmountPaise: number;
  refundAmountPaise: number;
  retentionAmountPaise: number;
  refundPercentage: number;
  tier: string;
  status: string;
  hoursBeforeSlot?: number;
  policyMessage?: string;
  createdAt: string;
}
export const paymentsApi = stryMutAct_9fa48("988") ? {} : (stryCov_9fa48("988"), {
  createOrder: stryMutAct_9fa48("989") ? () => undefined : (stryCov_9fa48("989"), (body: CreatePaymentOrderBody): Promise<CreatePaymentOrderResponse> => request<CreatePaymentOrderResponse>(stryMutAct_9fa48("990") ? "" : (stryCov_9fa48("990"), '/v1/payments/create-order'), stryMutAct_9fa48("991") ? {} : (stryCov_9fa48("991"), {
    method: stryMutAct_9fa48("992") ? "" : (stryCov_9fa48("992"), 'POST'),
    body: JSON.stringify(body)
  }))),
  verify: stryMutAct_9fa48("993") ? () => undefined : (stryCov_9fa48("993"), (body: VerifyPaymentBody): Promise<VerifyPaymentResponse> => request<VerifyPaymentResponse>(stryMutAct_9fa48("994") ? "" : (stryCov_9fa48("994"), '/v1/payments/verify'), stryMutAct_9fa48("995") ? {} : (stryCov_9fa48("995"), {
    method: stryMutAct_9fa48("996") ? "" : (stryCov_9fa48("996"), 'POST'),
    body: JSON.stringify(body)
  }))),
  receiptPdfUrl: stryMutAct_9fa48("997") ? () => undefined : (stryCov_9fa48("997"), (orderId: string): string => (stryMutAct_9fa48("998") ? "" : (stryCov_9fa48("998"), '/api/v1/payments/receipt/')) + orderId + (stryMutAct_9fa48("999") ? "" : (stryCov_9fa48("999"), '/pdf'))),
  appointmentReceiptPdfUrl: stryMutAct_9fa48("1000") ? () => undefined : (stryCov_9fa48("1000"), (appointmentId: string): string => (stryMutAct_9fa48("1001") ? "" : (stryCov_9fa48("1001"), '/api/v1/payments/receipt/appointment/')) + appointmentId + (stryMutAct_9fa48("1002") ? "" : (stryCov_9fa48("1002"), '/pdf'))),
  getNotificationAudit: stryMutAct_9fa48("1003") ? () => undefined : (stryCov_9fa48("1003"), (orderId: string): Promise<NotificationAuditLog[]> => request<NotificationAuditLog[]>(stryMutAct_9fa48("1004") ? `` : (stryCov_9fa48("1004"), `/v1/payments/${orderId}/notifications`))),
  getGlobalAudit: stryMutAct_9fa48("1005") ? () => undefined : (stryCov_9fa48("1005"), (): Promise<NotificationAuditLog[]> => request<NotificationAuditLog[]>(stryMutAct_9fa48("1006") ? "" : (stryCov_9fa48("1006"), '/v1/payments/notifications/audit'))),
  getRefundPreview: (appointmentId: string, simulatedHours?: number): Promise<RefundPreviewResponse> => {
    if (stryMutAct_9fa48("1007")) {
      {}
    } else {
      stryCov_9fa48("1007");
      const q = (stryMutAct_9fa48("1010") ? simulatedHours === undefined : stryMutAct_9fa48("1009") ? false : stryMutAct_9fa48("1008") ? true : (stryCov_9fa48("1008", "1009", "1010"), simulatedHours !== undefined)) ? stryMutAct_9fa48("1011") ? `` : (stryCov_9fa48("1011"), `?simulatedHours=${simulatedHours}`) : stryMutAct_9fa48("1012") ? "Stryker was here!" : (stryCov_9fa48("1012"), '');
      return request<RefundPreviewResponse>(stryMutAct_9fa48("1013") ? `` : (stryCov_9fa48("1013"), `/v1/payments/appointments/${appointmentId}/refund-preview${q}`));
    }
  },
  cancelAndRefund: stryMutAct_9fa48("1014") ? () => undefined : (stryCov_9fa48("1014"), (appointmentId: string, body?: CancelAndRefundBody): Promise<CancelAndRefundResponse> => request<CancelAndRefundResponse>(stryMutAct_9fa48("1015") ? `` : (stryCov_9fa48("1015"), `/v1/payments/appointments/${appointmentId}/cancel-and-refund`), stryMutAct_9fa48("1016") ? {} : (stryCov_9fa48("1016"), {
    method: stryMutAct_9fa48("1017") ? "" : (stryCov_9fa48("1017"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("1020") ? body && {} : stryMutAct_9fa48("1019") ? false : stryMutAct_9fa48("1018") ? true : (stryCov_9fa48("1018", "1019", "1020"), body || {}))
  }))),
  getRefundStatus: stryMutAct_9fa48("1021") ? () => undefined : (stryCov_9fa48("1021"), (appointmentId: string): Promise<PaymentRefund | null> => request<PaymentRefund | null>(stryMutAct_9fa48("1022") ? `` : (stryCov_9fa48("1022"), `/v1/payments/appointments/${appointmentId}/refund-status`)))
});
export const pharmacyCommerceApi = stryMutAct_9fa48("1023") ? {} : (stryCov_9fa48("1023"), {
  getCategories: stryMutAct_9fa48("1024") ? () => undefined : (stryCov_9fa48("1024"), (): Promise<MedicineCategory[]> => request<MedicineCategory[]>(stryMutAct_9fa48("1025") ? "" : (stryCov_9fa48("1025"), '/v1/pharmacy/categories'))),
  getMedicines: (params?: {
    categoryId?: string;
    search?: string;
    requiresPrescription?: boolean;
    page?: number;
    size?: number;
  }): Promise<{
    content: Medicine[];
    totalElements: number;
    totalPages: number;
  }> => {
    if (stryMutAct_9fa48("1026")) {
      {}
    } else {
      stryCov_9fa48("1026");
      const query = new URLSearchParams();
      if (stryMutAct_9fa48("1029") ? params.categoryId : stryMutAct_9fa48("1028") ? false : stryMutAct_9fa48("1027") ? true : (stryCov_9fa48("1027", "1028", "1029"), params?.categoryId)) query.append(stryMutAct_9fa48("1031") ? "" : (stryCov_9fa48("1031"), 'categoryId'), params.categoryId);
      if (stryMutAct_9fa48("1034") ? params.search : stryMutAct_9fa48("1033") ? false : stryMutAct_9fa48("1032") ? true : (stryCov_9fa48("1032", "1033", "1034"), params?.search)) query.append(stryMutAct_9fa48("1036") ? "" : (stryCov_9fa48("1036"), 'search'), params.search);
      if (stryMutAct_9fa48("1039") ? params?.requiresPrescription === undefined : stryMutAct_9fa48("1038") ? false : stryMutAct_9fa48("1037") ? true : (stryCov_9fa48("1037", "1038", "1039"), (stryMutAct_9fa48("1040") ? params.requiresPrescription : (stryCov_9fa48("1040"), params?.requiresPrescription)) !== undefined)) {
        if (stryMutAct_9fa48("1041")) {
          {}
        } else {
          stryCov_9fa48("1041");
          query.append(stryMutAct_9fa48("1043") ? "" : (stryCov_9fa48("1043"), 'requiresPrescription'), String(params.requiresPrescription));
        }
      }
      if (stryMutAct_9fa48("1046") ? params?.page === undefined : stryMutAct_9fa48("1045") ? false : stryMutAct_9fa48("1044") ? true : (stryCov_9fa48("1044", "1045", "1046"), (stryMutAct_9fa48("1047") ? params.page : (stryCov_9fa48("1047"), params?.page)) !== undefined)) query.append(stryMutAct_9fa48("1049") ? "" : (stryCov_9fa48("1049"), 'page'), String(params.page));
      if (stryMutAct_9fa48("1052") ? params?.size === undefined : stryMutAct_9fa48("1051") ? false : stryMutAct_9fa48("1050") ? true : (stryCov_9fa48("1050", "1051", "1052"), (stryMutAct_9fa48("1053") ? params.size : (stryCov_9fa48("1053"), params?.size)) !== undefined)) query.append(stryMutAct_9fa48("1055") ? "" : (stryCov_9fa48("1055"), 'size'), String(params.size));
      const qs = query.toString() ? stryMutAct_9fa48("1056") ? `` : (stryCov_9fa48("1056"), `?${query.toString()}`) : stryMutAct_9fa48("1057") ? "Stryker was here!" : (stryCov_9fa48("1057"), '');
      return request<{
        content: Medicine[];
        totalElements: number;
        totalPages: number;
      }>(stryMutAct_9fa48("1058") ? `` : (stryCov_9fa48("1058"), `/v1/pharmacy/medicines${qs}`));
    }
  },
  getFeaturedMedicines: stryMutAct_9fa48("1059") ? () => undefined : (stryCov_9fa48("1059"), (): Promise<Medicine[]> => request<Medicine[]>(stryMutAct_9fa48("1060") ? "" : (stryCov_9fa48("1060"), '/v1/pharmacy/medicines/featured'))),
  getMedicine: stryMutAct_9fa48("1061") ? () => undefined : (stryCov_9fa48("1061"), (id: string): Promise<Medicine> => request<Medicine>(stryMutAct_9fa48("1062") ? `` : (stryCov_9fa48("1062"), `/v1/pharmacy/medicines/${id}`))),
  getCart: stryMutAct_9fa48("1063") ? () => undefined : (stryCov_9fa48("1063"), (): Promise<Cart> => request<Cart>(stryMutAct_9fa48("1064") ? "" : (stryCov_9fa48("1064"), '/v1/pharmacy/cart'))),
  addToCart: stryMutAct_9fa48("1065") ? () => undefined : (stryCov_9fa48("1065"), (medicineId: string, quantity: number = 1): Promise<Cart> => request<Cart>(stryMutAct_9fa48("1066") ? "" : (stryCov_9fa48("1066"), '/v1/pharmacy/cart/items'), stryMutAct_9fa48("1067") ? {} : (stryCov_9fa48("1067"), {
    method: stryMutAct_9fa48("1068") ? "" : (stryCov_9fa48("1068"), 'POST'),
    body: JSON.stringify(stryMutAct_9fa48("1069") ? {} : (stryCov_9fa48("1069"), {
      medicineId,
      quantity
    }))
  }))),
  updateCartItem: stryMutAct_9fa48("1070") ? () => undefined : (stryCov_9fa48("1070"), (cartItemId: string, quantity: number): Promise<Cart> => request<Cart>(stryMutAct_9fa48("1071") ? `` : (stryCov_9fa48("1071"), `/v1/pharmacy/cart/items/${cartItemId}`), stryMutAct_9fa48("1072") ? {} : (stryCov_9fa48("1072"), {
    method: stryMutAct_9fa48("1073") ? "" : (stryCov_9fa48("1073"), 'PUT'),
    body: JSON.stringify(stryMutAct_9fa48("1074") ? {} : (stryCov_9fa48("1074"), {
      quantity
    }))
  }))),
  removeCartItem: stryMutAct_9fa48("1075") ? () => undefined : (stryCov_9fa48("1075"), (cartItemId: string): Promise<Cart> => request<Cart>(stryMutAct_9fa48("1076") ? `` : (stryCov_9fa48("1076"), `/v1/pharmacy/cart/items/${cartItemId}`), stryMutAct_9fa48("1077") ? {} : (stryCov_9fa48("1077"), {
    method: stryMutAct_9fa48("1078") ? "" : (stryCov_9fa48("1078"), 'DELETE')
  }))),
  clearCart: stryMutAct_9fa48("1079") ? () => undefined : (stryCov_9fa48("1079"), (): Promise<Cart> => request<Cart>(stryMutAct_9fa48("1080") ? "" : (stryCov_9fa48("1080"), '/v1/pharmacy/cart'), stryMutAct_9fa48("1081") ? {} : (stryCov_9fa48("1081"), {
    method: stryMutAct_9fa48("1082") ? "" : (stryCov_9fa48("1082"), 'DELETE')
  }))),
  createCheckoutOrder: stryMutAct_9fa48("1083") ? () => undefined : (stryCov_9fa48("1083"), (body: {
    deliveryName: string;
    deliveryPhone: string;
    deliveryStreet: string;
    deliveryCity: string;
    deliveryState: string;
    deliveryPincode: string;
    prescriptionId?: string;
    notes?: string;
    forceBuy?: boolean;
  }): Promise<PharmacyCheckoutResponse> => request<PharmacyCheckoutResponse>(stryMutAct_9fa48("1084") ? "" : (stryCov_9fa48("1084"), '/v1/pharmacy/checkout/create-order'), stryMutAct_9fa48("1085") ? {} : (stryCov_9fa48("1085"), {
    method: stryMutAct_9fa48("1086") ? "" : (stryCov_9fa48("1086"), 'POST'),
    body: JSON.stringify(body)
  }))),
  verifyPayment: stryMutAct_9fa48("1087") ? () => undefined : (stryCov_9fa48("1087"), (body: {
    razorpayOrderId: string;
    razorpayPaymentId: string;
    razorpaySignature: string;
  }): Promise<CommerceOrder> => request<CommerceOrder>(stryMutAct_9fa48("1088") ? "" : (stryCov_9fa48("1088"), '/v1/pharmacy/checkout/verify'), stryMutAct_9fa48("1089") ? {} : (stryCov_9fa48("1089"), {
    method: stryMutAct_9fa48("1090") ? "" : (stryCov_9fa48("1090"), 'POST'),
    body: JSON.stringify(body)
  }))),
  getMyOrders: stryMutAct_9fa48("1091") ? () => undefined : (stryCov_9fa48("1091"), (): Promise<CommerceOrder[]> => request<CommerceOrder[]>(stryMutAct_9fa48("1092") ? "" : (stryCov_9fa48("1092"), '/v1/pharmacy/me/orders'))),
  getOrderDetails: stryMutAct_9fa48("1093") ? () => undefined : (stryCov_9fa48("1093"), (orderId: string): Promise<CommerceOrder> => request<CommerceOrder>(stryMutAct_9fa48("1094") ? `` : (stryCov_9fa48("1094"), `/v1/pharmacy/me/orders/${orderId}`))),
  invoicePdfUrl: stryMutAct_9fa48("1095") ? () => undefined : (stryCov_9fa48("1095"), (orderId: string): string => stryMutAct_9fa48("1096") ? `` : (stryCov_9fa48("1096"), `/api/v1/pharmacy/me/orders/${orderId}/invoice/pdf`)),
  invoicePdfPublicUrl: stryMutAct_9fa48("1097") ? () => undefined : (stryCov_9fa48("1097"), (orderId: string): string => stryMutAct_9fa48("1098") ? `` : (stryCov_9fa48("1098"), `/api/v1/payments/receipt/pharmacy/${orderId}/pdf`))
});

// ---------- In-App & Browser Push Notifications ----------

export const notificationsApi = stryMutAct_9fa48("1099") ? {} : (stryCov_9fa48("1099"), {
  list: stryMutAct_9fa48("1100") ? () => undefined : (stryCov_9fa48("1100"), (): Promise<NotificationFeed> => request<NotificationFeed>(stryMutAct_9fa48("1101") ? "" : (stryCov_9fa48("1101"), '/v1/notifications'))),
  markRead: stryMutAct_9fa48("1102") ? () => undefined : (stryCov_9fa48("1102"), (id: string): Promise<UserNotification> => request<UserNotification>(stryMutAct_9fa48("1103") ? `` : (stryCov_9fa48("1103"), `/v1/notifications/${id}/read`), stryMutAct_9fa48("1104") ? {} : (stryCov_9fa48("1104"), {
    method: stryMutAct_9fa48("1105") ? "" : (stryCov_9fa48("1105"), 'PATCH')
  }))),
  markAllRead: stryMutAct_9fa48("1106") ? () => undefined : (stryCov_9fa48("1106"), (): Promise<number> => request<number>(stryMutAct_9fa48("1107") ? "" : (stryCov_9fa48("1107"), '/v1/notifications/read-all'), stryMutAct_9fa48("1108") ? {} : (stryCov_9fa48("1108"), {
    method: stryMutAct_9fa48("1109") ? "" : (stryCov_9fa48("1109"), 'PATCH')
  })))
});