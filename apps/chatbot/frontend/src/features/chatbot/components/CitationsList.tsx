import React, { useState } from 'react';
import { Citation } from '../types/chatbot';

interface CitationsListProps {
  citations?: Citation[];
}

export const CitationsList: React.FC<CitationsListProps> = ({ citations }) => {
  const [isOpen, setIsOpen] = useState(false);

  if (!citations || citations.length === 0) return null;

  return (
    <div className="mt-3 pt-3 border-t border-[#e5f1ed] text-xs">
      <button
        type="button"
        onClick={() => setIsOpen(!isOpen)}
        className="inline-flex items-center gap-2 rounded-full bg-[#f2faf7] hover:bg-[#e5f4ee] border border-[#d2e8e1] px-3 py-1.5 text-[11px] font-bold text-[#0d7a70] transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-[#0d7a70]"
        aria-expanded={isOpen}
      >
        <svg
          className={`w-3.5 h-3.5 transition-transform duration-200 ${isOpen ? 'rotate-90' : ''}`}
          fill="none"
          stroke="currentColor"
          strokeWidth="2.2"
          viewBox="0 0 24 24"
          aria-hidden="true"
        >
          <path strokeLinecap="round" strokeLinejoin="round" d="M9 5l7 7-7 7" />
        </svg>
        <span>
          {citations.length} Verified {citations.length === 1 ? 'Source' : 'Sources'} &amp; Citations
        </span>
      </button>

      {isOpen && (
        <div className="mt-2.5 space-y-2">
          {citations.map((c, idx) => (
            <div
              key={idx}
              className="p-3 bg-[#f6fbf9] rounded-xl border border-[#dcece7]"
            >
              <div className="flex flex-wrap items-center justify-between gap-2 text-[#103f3b] font-bold text-xs">
                <span className="break-words">{c.title}</span>
                {c.last_updated && (
                  <span className="rounded-full bg-white border border-[#dcece7] px-2 py-0.5 text-[10px] text-[#5c7d77] font-semibold shrink-0">
                    Updated: {c.last_updated}
                  </span>
                )}
              </div>
              <div className="text-[11px] font-semibold text-[#0d7a70] mt-1">
                Section: {c.section}
              </div>
              {c.snippet && (
                <p className="text-[11px] text-[#456761] mt-1.5 italic leading-relaxed line-clamp-3">
                  &ldquo;{c.snippet}&rdquo;
                </p>
              )}
              {c.source_url && /^(https?:\/\/|\/)/i.test(c.source_url) && (
                <a
                  href={c.source_url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="inline-flex items-center gap-1 mt-1.5 text-[11px] font-semibold text-[#0d7a70] underline hover:text-[#095d55]"
                >
                  View source
                </a>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
