import React, { useEffect, useRef, useState } from 'react';
import { Building2, Loader2 } from 'lucide-react';
import { WaveInput } from './WaveInput';
import { publicHospitalsApi } from '../services/api';
import type { Hospital } from '../types';

interface HospitalAutocompleteProps {
  /** Current text value (the hospital name). Controlled by the parent. */
  value: string;
  /**
   * Fired both while the user types and when a suggestion is clicked.
   * {@code hospitalId} is a UUID when a suggestion was picked, and
   * {@code undefined} when the user typed free-text (a hospital not in the
   * catalogue). Clearing the field is also {@code undefined}.
   */
  onChange: (name: string, hospitalId: string | undefined) => void;
  label?: string;
  id?: string;
}

/**
 * Typeahead backed by the public hospital catalogue
 * ({@code GET /api/v1/hospitals/public/search}). Queries are debounced
 * (~250ms) and capped at 8 results. Users keep the option to type a
 * hospital that isn't in the catalogue — they just won't get a UUID back.
 */
export const HospitalAutocomplete: React.FC<HospitalAutocompleteProps> = ({
  value,
  onChange,
  label = 'Hospital / clinic name (optional)',
  id = 'hospital',
}) => {
  const [suggestions, setSuggestions] = useState<Hospital[]>([]);
  const [open, setOpen] = useState(false);
  const [loading, setLoading] = useState(false);
  const [highlight, setHighlight] = useState<number>(-1);

  // Set to true the moment the user accepts a suggestion so the resulting
  // value change in the parent doesn't trigger a redundant refetch.
  const justPickedRef = useRef(false);
  const containerRef = useRef<HTMLDivElement | null>(null);

  // Debounced search
  useEffect(() => {
    if (justPickedRef.current) {
      justPickedRef.current = false;
      return;
    }
    const q = value.trim();
    if (q.length < 2) {
      setSuggestions([]);
      setOpen(false);
      return;
    }
    let cancelled = false;
    setLoading(true);
    const handle = setTimeout(() => {
      publicHospitalsApi.search({ q, limit: 8 })
        .then(list => {
          if (cancelled) return;
          setSuggestions(list);
          setOpen(list.length > 0);
          setHighlight(-1);
        })
        .catch(() => {
          if (cancelled) return;
          setSuggestions([]);
          setOpen(false);
        })
        .finally(() => { if (!cancelled) setLoading(false); });
    }, 250);
    return () => { cancelled = true; clearTimeout(handle); };
  }, [value]);

  // Click-outside closes the dropdown
  useEffect(() => {
    const onDocClick = (e: MouseEvent) => {
      if (!containerRef.current) return;
      if (!containerRef.current.contains(e.target as Node)) setOpen(false);
    };
    document.addEventListener('mousedown', onDocClick);
    return () => document.removeEventListener('mousedown', onDocClick);
  }, []);

  const pick = (h: Hospital) => {
    justPickedRef.current = true;
    onChange(h.name, h.id);
    setOpen(false);
    setHighlight(-1);
  };

  const handleKeyDown: React.KeyboardEventHandler<HTMLDivElement> = (e) => {
    if (!open || suggestions.length === 0) return;
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      setHighlight(h => Math.min(h + 1, suggestions.length - 1));
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      setHighlight(h => Math.max(h - 1, 0));
    } else if (e.key === 'Enter' && highlight >= 0) {
      e.preventDefault();
      pick(suggestions[highlight]);
    } else if (e.key === 'Escape') {
      setOpen(false);
    }
  };

  return (
    <div
      ref={containerRef}
      style={{ position: 'relative' }}
      onKeyDown={handleKeyDown}
    >
      <WaveInput
        id={id}
        label={label}
        type="text"
        value={value}
        onChange={(v) => onChange(v, undefined)}
        icon={<Building2 size={17} color="#0f766e" />}
        rightElement={loading ? <Loader2 size={14} className="animate-spin" color="#0f766e" /> : undefined}
        autoComplete="off"
      />

      {open && suggestions.length > 0 && (
        <ul
          role="listbox"
          style={{
            position: 'absolute',
            top: 'calc(100% + 4px)',
            left: 0,
            right: 0,
            zIndex: 20,
            margin: 0,
            padding: '6px 0',
            listStyle: 'none',
            background: '#fff',
            border: '1px solid rgba(15, 23, 42, 0.09)',
            borderRadius: 10,
            boxShadow: '0 8px 24px rgba(15, 118, 110, 0.12)',
            maxHeight: 280,
            overflowY: 'auto',
          }}
        >
          {suggestions.map((h, i) => {
            const subtitle = [h.city, h.state].filter(Boolean).join(', ');
            const isHi = i === highlight;
            return (
              <li
                key={h.id}
                role="option"
                aria-selected={isHi}
                // onMouseDown fires before the input's onBlur, so the click
                // still lands on a suggestion even if the input loses focus.
                onMouseDown={(e) => { e.preventDefault(); pick(h); }}
                onMouseEnter={() => setHighlight(i)}
                style={{
                  padding: '8px 12px',
                  cursor: 'pointer',
                  background: isHi ? '#f1f5f9' : 'transparent',
                  borderLeft: isHi ? '3px solid #334155' : '3px solid transparent',
                }}
              >
                <div style={{ fontSize: 13, fontWeight: 600, color: '#0b3f3a' }}>{h.name}</div>
                {subtitle && (
                  <div style={{ fontSize: 11, color: '#6b7280', marginTop: 2 }}>{subtitle}</div>
                )}
              </li>
            );
          })}
        </ul>
      )}
    </div>
  );
};
