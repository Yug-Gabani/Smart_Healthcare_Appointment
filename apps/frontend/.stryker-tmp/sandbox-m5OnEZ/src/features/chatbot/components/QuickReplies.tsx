// @ts-nocheck
import React from 'react';

interface QuickRepliesProps {
  suggestions?: string[];
  onSelect: (text: string) => void;
  disabled?: boolean;
}

function isPriorityAction(text: string): boolean {
  return /\b(book|emergency|911|urgent|appointment)\b/i.test(text);
}

export const QuickReplies: React.FC<QuickRepliesProps> = ({
  suggestions,
  onSelect,
  disabled,
}) => {
  if (!suggestions || suggestions.length === 0) return null;

  return (
    <div className="pc-quick-replies" aria-label="Suggested follow-up questions">
      {suggestions.map((text, idx) => {
        const priority = isPriorityAction(text);
        return (
          <button
            key={idx}
            type="button"
            onClick={() => onSelect(text)}
            disabled={disabled}
            className={`pc-quick-pill ${priority ? 'pc-quick-pill--priority' : ''}`}
          >
            <span className="pc-quick-dot" aria-hidden="true" />
            <span>{text}</span>
          </button>
        );
      })}
    </div>
  );
};
