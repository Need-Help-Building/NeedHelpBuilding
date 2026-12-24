"use client";

import { useId, useState, type CSSProperties } from "react";
import { calculator, type SliderField } from "@/content/home";

const number = new Intl.NumberFormat("en-IN", { maximumFractionDigits: 0 });
const rupees = new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 });

type Values = Record<SliderField["id"], number>;

const initial = Object.fromEntries(calculator.fields.map((f) => [f.id, f.value])) as Values;

export default function ManualWorkCalculator() {
  const id = useId();
  const [values, setValues] = useState<Values>(initial);

  const hoursPerYear = (values.tasks * values.minutes * 52) / 60;
  const results = [
    { label: calculator.results.month, value: number.format(hoursPerYear / 12) },
    { label: calculator.results.year, value: number.format(hoursPerYear) },
    { label: calculator.results.cost, value: rupees.format(hoursPerYear * values.rate) },
  ];

  return (
    <div className="rounded-panel bg-white p-6 shadow-float sm:p-10 lg:px-14 lg:py-12">
      <h3 className="rounded-full bg-violet-soft px-5 py-3 text-center text-base font-medium sm:text-lg">{calculator.title}</h3>

      <div className="mt-9 space-y-6">
        {calculator.fields.map((f) => {
          const value = values[f.id];
          const text = `${f.prefix ?? ""}${number.format(value)}`;
          return (
            <div key={f.id} className="flex items-center gap-4">
              <output
                htmlFor={`${id}-${f.id}`}
                className="grid h-11 w-[74px] shrink-0 place-items-center rounded-full bg-violet-wash text-[15px] font-medium text-violet-strong tabular-nums"
              >
                {text}
              </output>
              <div className="min-w-0 flex-1">
                <label htmlFor={`${id}-${f.id}`} className="block text-[15px]">
                  {f.label}
                </label>
                <input
                  id={`${id}-${f.id}`}
                  type="range"
                  min={f.min}
                  max={f.max}
                  step={f.step}
                  value={value}
                  aria-valuetext={text}
                  onChange={(e) => setValues((v) => ({ ...v, [f.id]: Number(e.target.value) }))}
                  className="slider block"
                  style={{ "--fill": `${((value - f.min) / (f.max - f.min)) * 100}%` } as CSSProperties}
                />
              </div>
            </div>
          );
        })}
      </div>

      <dl className="mt-8 space-y-3 border-t border-ink/10 pt-7" aria-live="polite">
        {results.map((r) => (
          <div key={r.label} className="flex items-baseline justify-between gap-4">
            <dt className="text-[15px]">{r.label}</dt>
            <dd className="text-lg font-medium text-violet-strong tabular-nums">{r.value}</dd>
          </div>
        ))}
      </dl>
      <p className="mt-7 text-[13px] leading-relaxed text-body">{calculator.note}</p>
    </div>
  );
}
