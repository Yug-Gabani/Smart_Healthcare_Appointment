import React, { useState } from 'react';
import type { Citation } from '../types/chatbot';

interface CitationsListProps {
  citations?: Citation[];
}

export const CitationsList: React.FC<CitationsListProps> = ({ citations }) => {
  const [isOpen, setIsOpen] = useState(false);

  if (!citations || citations.length === 0) return null;

  return (
    <div className="pc-citations">
      <button
        type="button"
        onClick={() => setIsOpen(!isOpen)}
        className="pc-citations-toggle"
        aria-expanded={isOpen}
      >
        <svg
          width="14"
          height="14"
          fill="none"
          stroke="currentColor"
          strokeWidth="1.75"
          viewBox="0 0 24 24"
          style={{
            transform: isOpen ? 'rotate(90deg)' : 'rotate(0deg)',
            transition: 'transform 0.16s cubic-bezier(0.22, 1, 0.36, 1)',
          }}
          aria-hidden="true"
        >
          <path strokeLinecap="round" strokeLinejoin="round" d="M9 5l7 7-7 7" />
        </svg>
        <span style={{ fontVariantNumeric: 'tabular-nums' }}>
          {citations.length} Verified {citations.length === 1 ? 'source' : 'sources'}
        </span>
      </button>

      {isOpen && (
        <div className="pc-citations-list">
          {citations.map((c, idx) => (
            <div key={idx} className="pc-citation-card">
              <div className="pc-citation-head">
                <span>{c.title}</span>
                {c.last_updated && (
                  <span className="pc-citation-date">Updated: {c.last_updated}</span>
                )}
              </div>
              <div className="pc-citation-section">Section: {c.section}</div>
              {c.snippet && (
                <p className="pc-citation-snippet">&ldquo;{c.snippet}&rdquo;</p>
              )}
              {c.source_url && /^(https?:\/\/|\/)/i.test(c.source_url) && (
                <a
                  href={c.source_url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="pc-msg-link"
                  style={{ display: 'inline-block', marginTop: 4, fontSize: 11.5 }}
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
