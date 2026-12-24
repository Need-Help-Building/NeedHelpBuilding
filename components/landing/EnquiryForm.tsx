"use client";

import { useRef, useState, type FormEvent } from "react";
import { enquiry } from "@/content/home";
import { mailto, whatsapp } from "@/content/site";

type Errors = Partial<Record<"name" | "details", string>>;

const field = "w-full rounded-inner border border-ink/50 bg-white px-4 text-base text-ink";

/** Builds a message from the answers and opens it in WhatsApp or the visitor's email app. */
export default function EnquiryForm() {
  const form = useRef<HTMLFormElement>(null);
  const [errors, setErrors] = useState<Errors>({});

  function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const data = new FormData(e.currentTarget);
    const get = (k: string) => String(data.get(k) ?? "").trim();
    const next: Errors = {};
    if (!get("name")) next.name = enquiry.errors.name;
    if (!get("details")) next.details = enquiry.errors.details;
    setErrors(next);
    const first = Object.keys(next)[0];
    if (first) {
      form.current?.querySelector<HTMLElement>(`[name="${first}"]`)?.focus();
      return;
    }
    const lines = [`Hi NHB, I'm ${get("name")}${get("business") ? ` from ${get("business")}` : ""}.`, `I need: ${get("need")}`, "", get("details")];
    const via = (e.nativeEvent as SubmitEvent).submitter?.getAttribute("value");
    if (via === "email") window.location.href = mailto(`Enquiry: ${get("need")}`, lines.join("\n"));
    else window.open(whatsapp(lines.join("\n")), "_blank", "noopener,noreferrer");
  }

  const { labels } = enquiry;
  return (
    <form ref={form} noValidate onSubmit={submit} aria-labelledby="enquiry-title" className="rounded-card bg-white p-5 text-ink shadow-float md:p-7">
      <h3 id="enquiry-title" className="text-2xl tracking-[-0.02em]">
        {enquiry.title}
      </h3>
      <div className="mt-5 grid gap-4 text-[15px] sm:grid-cols-2">
        <label className="grid content-start gap-1.5">
          {labels.name}
          <input name="name" autoComplete="name" maxLength={80} required aria-invalid={!!errors.name} aria-describedby={errors.name ? "name-error" : undefined} className={`${field} h-12`} />
          {errors.name && (
            <span id="name-error" className="text-sm text-red-700">
              {errors.name}
            </span>
          )}
        </label>
        <label className="grid content-start gap-1.5">
          <span>
            {labels.business} <span className="font-light text-body">({labels.optional})</span>
          </span>
          <input name="business" autoComplete="organization" maxLength={80} className={`${field} h-12`} />
        </label>
        <label className="grid gap-1.5 sm:col-span-2">
          {labels.need}
          <select name="need" className={`${field} h-12`}>
            {enquiry.needs.map((n) => (
              <option key={n}>{n}</option>
            ))}
          </select>
        </label>
        <label className="grid gap-1.5 sm:col-span-2">
          {labels.details}
          <textarea name="details" rows={3} maxLength={900} required aria-invalid={!!errors.details} aria-describedby={errors.details ? "details-error" : undefined} className={`${field} py-3`} />
          {errors.details && (
            <span id="details-error" className="text-sm text-red-700">
              {errors.details}
            </span>
          )}
        </label>
      </div>
      <div className="mt-5 flex flex-wrap gap-3">
        <button type="submit" value="whatsapp" className="min-h-12 rounded-full bg-accent-strong px-6 text-[15px] text-white transition-colors hover:bg-accent-deep">
          {enquiry.whatsapp}
        </button>
        <button type="submit" value="email" className="min-h-12 rounded-full border border-accent-strong px-6 text-[15px] text-accent-strong transition-colors hover:bg-accent-wash">
          {enquiry.email}
        </button>
      </div>
      <p className="mt-3 text-sm font-light text-body">{enquiry.hint}</p>
    </form>
  );
}
