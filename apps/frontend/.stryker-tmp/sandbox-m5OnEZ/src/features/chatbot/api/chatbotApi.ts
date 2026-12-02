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
import type { FeedbackPayload, Citation, ChatStreamEventMetadata } from '../types/chatbot';
export function resolveChatbotBase(rawUrl?: string): string {
  if (stryMutAct_9fa48("43")) {
    {}
  } else {
    stryCov_9fa48("43");
    return stryMutAct_9fa48("46") ? rawUrl?.replace(/\/$/, '') && '/ai/chatbot' : stryMutAct_9fa48("45") ? false : stryMutAct_9fa48("44") ? true : (stryCov_9fa48("44", "45", "46"), (stryMutAct_9fa48("47") ? rawUrl.replace(/\/$/, '') : (stryCov_9fa48("47"), rawUrl?.replace(stryMutAct_9fa48("48") ? /\// : (stryCov_9fa48("48"), /\/$/), stryMutAct_9fa48("49") ? "Stryker was here!" : (stryCov_9fa48("49"), '')))) || (stryMutAct_9fa48("50") ? "" : (stryCov_9fa48("50"), '/ai/chatbot')));
  }
}
const BASE_URL = resolveChatbotBase(import.meta.env?.VITE_CHATBOT_API_URL as string | undefined);
export async function sendMessageApi(message: string, sessionId?: string, token?: string): Promise<{
  session_id: string;
  message_id: number;
  content: string;
  info_badge: 'verified' | 'general';
  citations: Citation[];
  route: string;
  latency_ms: number;
  is_emergency: boolean;
  suggested_actions: string[];
}> {
  if (stryMutAct_9fa48("51")) {
    {}
  } else {
    stryCov_9fa48("51");
    const headers: Record<string, string> = stryMutAct_9fa48("52") ? {} : (stryCov_9fa48("52"), {
      'Content-Type': stryMutAct_9fa48("53") ? "" : (stryCov_9fa48("53"), 'application/json')
    });
    if (stryMutAct_9fa48("55") ? false : stryMutAct_9fa48("54") ? true : (stryCov_9fa48("54", "55"), token)) {
      if (stryMutAct_9fa48("56")) {
        {}
      } else {
        stryCov_9fa48("56");
        headers[stryMutAct_9fa48("57") ? "" : (stryCov_9fa48("57"), 'Authorization')] = stryMutAct_9fa48("58") ? `` : (stryCov_9fa48("58"), `Bearer ${token}`);
      }
    }
    const res = await fetch(stryMutAct_9fa48("59") ? `` : (stryCov_9fa48("59"), `${BASE_URL}/message`), stryMutAct_9fa48("60") ? {} : (stryCov_9fa48("60"), {
      method: stryMutAct_9fa48("61") ? "" : (stryCov_9fa48("61"), 'POST'),
      headers,
      body: JSON.stringify(stryMutAct_9fa48("62") ? {} : (stryCov_9fa48("62"), {
        message,
        session_id: stryMutAct_9fa48("65") ? sessionId && null : stryMutAct_9fa48("64") ? false : stryMutAct_9fa48("63") ? true : (stryCov_9fa48("63", "64", "65"), sessionId || null)
      }))
    }));
    if (stryMutAct_9fa48("68") ? false : stryMutAct_9fa48("67") ? true : stryMutAct_9fa48("66") ? res.ok : (stryCov_9fa48("66", "67", "68"), !res.ok)) {
      if (stryMutAct_9fa48("69")) {
        {}
      } else {
        stryCov_9fa48("69");
        const err = await res.json().catch(stryMutAct_9fa48("70") ? () => undefined : (stryCov_9fa48("70"), () => stryMutAct_9fa48("71") ? {} : (stryCov_9fa48("71"), {
          detail: stryMutAct_9fa48("72") ? "" : (stryCov_9fa48("72"), 'Request failed')
        })));
        throw new Error(stryMutAct_9fa48("76") ? err.detail && `Server error: ${res.status}` : stryMutAct_9fa48("75") ? false : stryMutAct_9fa48("74") ? true : (stryCov_9fa48("74", "75", "76"), err.detail || (stryMutAct_9fa48("77") ? `` : (stryCov_9fa48("77"), `Server error: ${res.status}`))));
      }
    }
    return res.json();
  }
}
export async function streamMessageApi(message: string, sessionId: string | null, token: string | undefined, callbacks: {
  onMetadata: (meta: ChatStreamEventMetadata) => void;
  onToken: (token: string) => void;
  onCitations: (citations: Citation[]) => void;
  onDone: (data: {
    message_id: number;
    latency_ms: number;
  }) => void;
  onError: (error: Error) => void;
}): Promise<void> {
  if (stryMutAct_9fa48("78")) {
    {}
  } else {
    stryCov_9fa48("78");
    const headers: Record<string, string> = stryMutAct_9fa48("79") ? {} : (stryCov_9fa48("79"), {
      'Content-Type': stryMutAct_9fa48("80") ? "" : (stryCov_9fa48("80"), 'application/json')
    });
    if (stryMutAct_9fa48("82") ? false : stryMutAct_9fa48("81") ? true : (stryCov_9fa48("81", "82"), token)) {
      if (stryMutAct_9fa48("83")) {
        {}
      } else {
        stryCov_9fa48("83");
        headers[stryMutAct_9fa48("84") ? "" : (stryCov_9fa48("84"), 'Authorization')] = stryMutAct_9fa48("85") ? `` : (stryCov_9fa48("85"), `Bearer ${token}`);
      }
    }
    try {
      if (stryMutAct_9fa48("86")) {
        {}
      } else {
        stryCov_9fa48("86");
        const res = await fetch(stryMutAct_9fa48("87") ? `` : (stryCov_9fa48("87"), `${BASE_URL}/stream`), stryMutAct_9fa48("88") ? {} : (stryCov_9fa48("88"), {
          method: stryMutAct_9fa48("89") ? "" : (stryCov_9fa48("89"), 'POST'),
          headers,
          body: JSON.stringify(stryMutAct_9fa48("90") ? {} : (stryCov_9fa48("90"), {
            message,
            session_id: stryMutAct_9fa48("93") ? sessionId && null : stryMutAct_9fa48("92") ? false : stryMutAct_9fa48("91") ? true : (stryCov_9fa48("91", "92", "93"), sessionId || null)
          }))
        }));
        if (stryMutAct_9fa48("96") ? false : stryMutAct_9fa48("95") ? true : stryMutAct_9fa48("94") ? res.ok : (stryCov_9fa48("94", "95", "96"), !res.ok)) {
          if (stryMutAct_9fa48("97")) {
            {}
          } else {
            stryCov_9fa48("97");
            const err = await res.json().catch(stryMutAct_9fa48("98") ? () => undefined : (stryCov_9fa48("98"), () => stryMutAct_9fa48("99") ? {} : (stryCov_9fa48("99"), {
              detail: stryMutAct_9fa48("100") ? "" : (stryCov_9fa48("100"), 'Streaming failed')
            })));
            throw new Error(stryMutAct_9fa48("104") ? err.detail && `HTTP Error ${res.status}` : stryMutAct_9fa48("103") ? false : stryMutAct_9fa48("102") ? true : (stryCov_9fa48("102", "103", "104"), err.detail || (stryMutAct_9fa48("105") ? `` : (stryCov_9fa48("105"), `HTTP Error ${res.status}`))));
          }
        }
        if (stryMutAct_9fa48("108") ? false : stryMutAct_9fa48("107") ? true : stryMutAct_9fa48("106") ? res.body : (stryCov_9fa48("106", "107", "108"), !res.body)) {
          if (stryMutAct_9fa48("109")) {
            {}
          } else {
            stryCov_9fa48("109");
            throw new Error(stryMutAct_9fa48("111") ? "" : (stryCov_9fa48("111"), 'Response body is missing for streaming'));
          }
        }
        const reader = res.body.getReader();
        const decoder = new TextDecoder(stryMutAct_9fa48("112") ? "" : (stryCov_9fa48("112"), 'utf-8'));
        let buffer = stryMutAct_9fa48("113") ? "Stryker was here!" : (stryCov_9fa48("113"), '');
        while (stryMutAct_9fa48("115") ? false : stryMutAct_9fa48("114") ? false : (stryCov_9fa48("114", "115"), true)) {
          if (stryMutAct_9fa48("116")) {
            {}
          } else {
            stryCov_9fa48("116");
            const {
              done,
              value
            } = await reader.read();
            if (stryMutAct_9fa48("118") ? false : stryMutAct_9fa48("117") ? true : (stryCov_9fa48("117", "118"), done)) break;
            stryMutAct_9fa48("119") ? buffer -= decoder.decode(value, {
              stream: true
            }) : (stryCov_9fa48("119"), buffer += decoder.decode(value, stryMutAct_9fa48("120") ? {} : (stryCov_9fa48("120"), {
              stream: stryMutAct_9fa48("121") ? false : (stryCov_9fa48("121"), true)
            })));
            const lines = buffer.split(stryMutAct_9fa48("122") ? "" : (stryCov_9fa48("122"), '\n\n'));
            buffer = stryMutAct_9fa48("125") ? lines.pop() && '' : stryMutAct_9fa48("124") ? false : stryMutAct_9fa48("123") ? true : (stryCov_9fa48("123", "124", "125"), lines.pop() || (stryMutAct_9fa48("126") ? "Stryker was here!" : (stryCov_9fa48("126"), '')));
            for (const block of lines) {
              if (stryMutAct_9fa48("127")) {
                {}
              } else {
                stryCov_9fa48("127");
                if (stryMutAct_9fa48("130") ? false : stryMutAct_9fa48("129") ? true : stryMutAct_9fa48("128") ? block.trim() : (stryCov_9fa48("128", "129", "130"), !(stryMutAct_9fa48("131") ? block : (stryCov_9fa48("131"), block.trim())))) continue;
                const eventMatch = block.match(stryMutAct_9fa48("135") ? /event:\s*([^a-zA-Z0-9_-]+)/ : stryMutAct_9fa48("134") ? /event:\s*([a-zA-Z0-9_-])/ : stryMutAct_9fa48("133") ? /event:\S*([a-zA-Z0-9_-]+)/ : stryMutAct_9fa48("132") ? /event:\s([a-zA-Z0-9_-]+)/ : (stryCov_9fa48("132", "133", "134", "135"), /event:\s*([a-zA-Z0-9_-]+)/));
                const dataMatch = block.match(stryMutAct_9fa48("138") ? /data:\s*(.)/s : stryMutAct_9fa48("137") ? /data:\S*(.+)/s : stryMutAct_9fa48("136") ? /data:\s(.+)/s : (stryCov_9fa48("136", "137", "138"), /data:\s*(.+)/s));
                if (stryMutAct_9fa48("141") ? eventMatch || dataMatch : stryMutAct_9fa48("140") ? false : stryMutAct_9fa48("139") ? true : (stryCov_9fa48("139", "140", "141"), eventMatch && dataMatch)) {
                  if (stryMutAct_9fa48("142")) {
                    {}
                  } else {
                    stryCov_9fa48("142");
                    const eventType = eventMatch[1];
                    const rawData = dataMatch[1];
                    try {
                      if (stryMutAct_9fa48("143")) {
                        {}
                      } else {
                        stryCov_9fa48("143");
                        const parsed = JSON.parse(rawData);
                        if (stryMutAct_9fa48("146") ? eventType !== 'metadata' : stryMutAct_9fa48("145") ? false : stryMutAct_9fa48("144") ? true : (stryCov_9fa48("144", "145", "146"), eventType === (stryMutAct_9fa48("147") ? "" : (stryCov_9fa48("147"), 'metadata')))) {
                          if (stryMutAct_9fa48("148")) {
                            {}
                          } else {
                            stryCov_9fa48("148");
                            if (stryMutAct_9fa48("149")) {
                              ;
                            } else {
                              stryCov_9fa48("149");
                              callbacks.onMetadata(parsed);
                            }
                          }
                        } else if (stryMutAct_9fa48("152") ? eventType !== 'token' : stryMutAct_9fa48("151") ? false : stryMutAct_9fa48("150") ? true : (stryCov_9fa48("150", "151", "152"), eventType === (stryMutAct_9fa48("153") ? "" : (stryCov_9fa48("153"), 'token')))) {
                          if (stryMutAct_9fa48("154")) {
                            {}
                          } else {
                            stryCov_9fa48("154");
                            if (stryMutAct_9fa48("155")) {
                              ;
                            } else {
                              stryCov_9fa48("155");
                              callbacks.onToken(parsed.token);
                            }
                          }
                        } else if (stryMutAct_9fa48("158") ? eventType !== 'citations' : stryMutAct_9fa48("157") ? false : stryMutAct_9fa48("156") ? true : (stryCov_9fa48("156", "157", "158"), eventType === (stryMutAct_9fa48("159") ? "" : (stryCov_9fa48("159"), 'citations')))) {
                          if (stryMutAct_9fa48("160")) {
                            {}
                          } else {
                            stryCov_9fa48("160");
                            if (stryMutAct_9fa48("161")) {
                              ;
                            } else {
                              stryCov_9fa48("161");
                              callbacks.onCitations(parsed);
                            }
                          }
                        } else if (stryMutAct_9fa48("164") ? eventType !== 'done' : stryMutAct_9fa48("163") ? false : stryMutAct_9fa48("162") ? true : (stryCov_9fa48("162", "163", "164"), eventType === (stryMutAct_9fa48("165") ? "" : (stryCov_9fa48("165"), 'done')))) {
                          if (stryMutAct_9fa48("166")) {
                            {}
                          } else {
                            stryCov_9fa48("166");
                            if (stryMutAct_9fa48("167")) {
                              ;
                            } else {
                              stryCov_9fa48("167");
                              callbacks.onDone(parsed);
                            }
                          }
                        }
                      }
                    } catch (e) {
                      if (stryMutAct_9fa48("168")) {
                        {}
                      } else {
                        stryCov_9fa48("168");
                        console.error(stryMutAct_9fa48("170") ? "" : (stryCov_9fa48("170"), 'SSE parse error:'), e, rawData);
                      }
                    }
                  }
                }
              }
            }
          }
        }
      }
    } catch (err: unknown) {
      if (stryMutAct_9fa48("171")) {
        {}
      } else {
        stryCov_9fa48("171");
        callbacks.onError(err instanceof Error ? err : new Error(stryMutAct_9fa48("173") ? "" : (stryCov_9fa48("173"), 'Streaming failed')));
      }
    }
  }
}
export async function submitFeedbackApi(payload: FeedbackPayload, token?: string): Promise<void> {
  if (stryMutAct_9fa48("174")) {
    {}
  } else {
    stryCov_9fa48("174");
    const headers: Record<string, string> = stryMutAct_9fa48("175") ? {} : (stryCov_9fa48("175"), {
      'Content-Type': stryMutAct_9fa48("176") ? "" : (stryCov_9fa48("176"), 'application/json')
    });
    if (stryMutAct_9fa48("178") ? false : stryMutAct_9fa48("177") ? true : (stryCov_9fa48("177", "178"), token)) {
      if (stryMutAct_9fa48("179")) {
        {}
      } else {
        stryCov_9fa48("179");
        headers[stryMutAct_9fa48("180") ? "" : (stryCov_9fa48("180"), 'Authorization')] = stryMutAct_9fa48("181") ? `` : (stryCov_9fa48("181"), `Bearer ${token}`);
      }
    }
    await fetch(stryMutAct_9fa48("182") ? `` : (stryCov_9fa48("182"), `${BASE_URL}/feedback`), stryMutAct_9fa48("183") ? {} : (stryCov_9fa48("183"), {
      method: stryMutAct_9fa48("184") ? "" : (stryCov_9fa48("184"), 'POST'),
      headers,
      body: JSON.stringify(payload)
    }));
  }
}
export async function clearSessionApi(sessionId: string, token?: string): Promise<void> {
  if (stryMutAct_9fa48("185")) {
    {}
  } else {
    stryCov_9fa48("185");
    const headers: Record<string, string> = {};
    if (stryMutAct_9fa48("187") ? false : stryMutAct_9fa48("186") ? true : (stryCov_9fa48("186", "187"), token)) {
      if (stryMutAct_9fa48("188")) {
        {}
      } else {
        stryCov_9fa48("188");
        headers[stryMutAct_9fa48("189") ? "" : (stryCov_9fa48("189"), 'Authorization')] = stryMutAct_9fa48("190") ? `` : (stryCov_9fa48("190"), `Bearer ${token}`);
      }
    }
    await fetch(stryMutAct_9fa48("191") ? `` : (stryCov_9fa48("191"), `${BASE_URL}/sessions/${sessionId}`), stryMutAct_9fa48("192") ? {} : (stryCov_9fa48("192"), {
      method: stryMutAct_9fa48("193") ? "" : (stryCov_9fa48("193"), 'DELETE'),
      headers
    }));
  }
}