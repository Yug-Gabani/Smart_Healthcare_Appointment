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
    <div
      className="flex flex-wrap items-center gap-2 py-1"
      aria-label="Suggested follow-up questions"
    >
      {suggestions.map((text, idx) => {
        const priority = isPriorityAction(text);
        return (
          <button
            key={idx}
            type="button"
            onClick={() => onSelect(text)}
            disabled={disabled}
            className={`max-w-full inline-flex items-center gap-1.5 text-left whitespace-normal rounded-full px-3.5 py-1.5 min-h-[34px] text-xs font-semibold border transition-all focus:outline-none focus-visible:ring-2 focus-visible:ring-[#0d7a70] disabled:opacity-50 disabled:cursor-not-allowed ${
              priority
                ? 'bg-[#fff5f3] text-[#c84336] border-[#f5c2bc] hover:bg-[#ffe8e4] hover:border-[#f46a5c]'
                : 'bg-[#f2faf7] text-[#0d7a70] border-[#cce4dd] hover:bg-[#e2f3ed] hover:border-[#0d7a70]/45'
            }`}
          >
            <span
              className={`w-1.5 h-1.5 rounded-full shrink-0 ${
                priority ? 'bg-[#f46a5c]' : 'bg-[#0d7a70]'
              }`}
              aria-hidden="true"
            />
            <span>{text}</span>
          </button>
        );
      })}
    </div>
  );
};
