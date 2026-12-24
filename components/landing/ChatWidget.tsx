"use client";

import { useEffect, useRef, useState, type FormEvent } from "react";
import { Phone, Send, X } from "lucide-react";
import SmartLink from "@/components/ui/SmartLink";
import { chat, enquiry, type LinkItem } from "@/content/home";
import { site, whatsapp } from "@/content/site";

interface Message {
  role: "user" | "assistant";
  text: string;
  links?: LinkItem[];
}

const TEASER_KEY = "nhb-chat-teaser";
const TEASER_DELAY_MS = 8000;

function WhatsAppMark() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden className="size-6 fill-current">
      <path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.200 8.200 0 0 1-4.200-1.150l-.3-.18-3 .78.8-2.900-.2-.300A8.200 8.200 0 1 1 12 20.200Zm4.500-6.130c-.250-.120-1.460-.720-1.680-.800-.230-.080-.390-.120-.560.120-.160.250-.640.800-.780.970-.140.160-.290.180-.540.060a6.700 6.700 0 0 1-3.360-2.930c-.250-.440.250-.410.720-1.360.080-.160.040-.300-.020-.420-.060-.120-.560-1.340-.760-1.840-.200-.480-.410-.420-.560-.420h-.480c-.160 0-.430.060-.660.300-.230.250-.860.850-.860 2.070s.890 2.400 1.010 2.560c.120.170 1.750 2.670 4.240 3.740 1.580.680 2.190.740 2.980.620.480-.070 1.460-.600 1.670-1.180.210-.580.210-1.070.140-1.180-.060-.100-.220-.160-.470-.290Z" />
    </svg>
  );
}

function ChatMark() {
  return (
    <svg viewBox="0 0 28 28" fill="none" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden className="size-7 stroke-current">
      <path d="M7 5h14a4 4 0 0 1 4 4v8a4 4 0 0 1-4 4h-7l-6 4v-4H7a4 4 0 0 1-4-4V9a4 4 0 0 1 4-4Z" />
      <path d="M10 11v2M18 11v2M10.500 16.500c2 1.500 5 1.500 7 0" />
    </svg>
  );
}

/** WhatsApp and call buttons on the left, the assistant on the right. Answers come from /api/chat. */
export default function ChatWidget() {
  const [open, setOpen] = useState(false);
  const [teaser, setTeaser] = useState(false);
  const [busy, setBusy] = useState(false);
  const [messages, setMessages] = useState<Message[]>([{ role: "assistant", text: chat.greeting }]);
  const launcher = useRef<HTMLButtonElement>(null);
  const input = useRef<HTMLInputElement>(null);
  const log = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const timer = setTimeout(() => {
      try {
        if (sessionStorage.getItem(TEASER_KEY)) return;
        sessionStorage.setItem(TEASER_KEY, "1");
      } catch {
        return; // Storage blocked: skip the prompt rather than show it on every page.
      }
      setTeaser(true);
    }, TEASER_DELAY_MS);
    return () => clearTimeout(timer);
  }, []);

  useEffect(() => {
    if (open) input.current?.focus();
  }, [open]);

  useEffect(() => {
    log.current?.scrollTo({ top: log.current.scrollHeight });
  }, [messages, busy, open]);

  function show() {
    try {
      sessionStorage.setItem(TEASER_KEY, "1");
    } catch {}
    setTeaser(false);
    setOpen(true);
  }

  function hide() {
    setOpen(false);
    launcher.current?.focus();
  }

  async function ask(question: string) {
    const text = question.trim();
    if (!text || busy) return;
    const next: Message[] = [...messages, { role: "user", text }];
    setMessages(next);
    setBusy(true);
    let answer: Message;
    try {
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ messages: next.slice(-8).map(({ role, text }) => ({ role, text })) }),
      });
      if (!res.ok) throw new Error(String(res.status));
      const data: { reply: string; links: LinkItem[] } = await res.json();
      answer = { role: "assistant", text: data.reply, links: data.links };
    } catch {
      answer = { role: "assistant", text: chat.failed, links: [{ label: "WhatsApp us", href: whatsapp(`Hi NHB, ${text}`) }] };
    }
    setMessages([...next, answer]);
    setBusy(false);
  }

  function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const text = input.current?.value ?? "";
    if (!text.trim() || busy) return;
    if (input.current) input.current.value = "";
    void ask(text);
  }

  const round = "grid size-12 place-items-center rounded-full border border-white/40 text-white shadow-float transition-colors";

  return (
    <aside aria-label="Contact and chat">
      <div className="fixed bottom-4 left-4 z-40 flex gap-2 md:bottom-6 md:left-6 md:flex-col lg:left-1 min-[1400px]:left-6">
        <a href={site.whatsapp} target="_blank" rel="noopener noreferrer" aria-label="WhatsApp us (opens in a new tab)" className={`${round} bg-accent-strong hover:bg-accent-deep`}>
          <WhatsAppMark />
        </a>
        <a href={enquiry.call.href} aria-label={enquiry.call.label} className={`${round} bg-night hover:bg-accent-deep`}>
          <Phone aria-hidden className="size-5" />
        </a>
      </div>

      {teaser && !open && (
        <div className="fixed right-4 bottom-22 z-40 w-64 rounded-card bg-white p-5 shadow-float motion-safe:animate-enter md:right-6 md:bottom-26">
          <button type="button" aria-label="Dismiss" onClick={() => setTeaser(false)} className="absolute top-2 right-2 grid size-8 place-items-center rounded-full text-body hover:bg-accent-wash">
            <X aria-hidden className="size-4" />
          </button>
          <p className="pr-5 text-[15px] leading-snug">{chat.teaser}</p>
          <button type="button" onClick={show} className="mt-3 rounded-md text-[15px] font-medium text-accent-strong underline underline-offset-4">
            Start chatting
          </button>
        </div>
      )}

      <button
        ref={launcher}
        type="button"
        aria-expanded={open}
        aria-controls="nhb-chat"
        aria-label={open ? "Close chat" : "Chat with NHB's assistant"}
        onClick={() => (open ? hide() : show())}
        className="fixed right-4 bottom-4 z-40 grid size-14 place-items-center rounded-full border-2 border-white bg-sun text-ink shadow-float transition-colors hover:bg-white md:right-6 md:bottom-6 md:size-16"
      >
        {open ? <X aria-hidden className="size-6" /> : <ChatMark />}
      </button>

      <section
        id="nhb-chat"
        role="dialog"
        aria-label={chat.name}
        hidden={!open}
        onKeyDown={(e) => e.key === "Escape" && hide()}
        className="fixed inset-x-3 bottom-20 z-50 flex h-[min(560px,calc(100dvh-7rem))] flex-col overflow-hidden rounded-card bg-white shadow-float ring-1 ring-ink/10 [&[hidden]]:hidden sm:left-auto sm:w-[384px] md:right-6 md:bottom-26"
      >
        <header className="on-accent flex items-center justify-between bg-night py-3 pr-3 pl-5 text-white">
          <h2 className="text-base font-medium">{chat.name}</h2>
          <button type="button" aria-label="Close chat" onClick={hide} className="grid size-10 place-items-center rounded-full hover:bg-white/15">
            <X aria-hidden className="size-5" />
          </button>
        </header>
        <div ref={log} role="log" tabIndex={0} aria-label="Conversation" className="flex grow flex-col gap-3 overflow-y-auto p-4 text-[15px] leading-relaxed">
          {messages.map((m, i) => (
            <div key={i} className={m.role === "user" ? "max-w-[85%] self-end" : "max-w-[92%] self-start"}>
              <p className={`rounded-inner px-4 py-2.5 break-words ${m.role === "user" ? "bg-accent-strong text-white" : "bg-accent-wash"}`}>
                <span className="sr-only">{m.role === "user" ? "You: " : "Assistant: "}</span>
                {m.text}
              </p>
              {!!m.links?.length && (
                <ul className="mt-2 flex flex-wrap gap-2 text-sm">
                  {m.links.map((l) => (
                    <li key={l.href + l.label}>
                      <SmartLink
                        href={l.href}
                        onClick={() => l.href.startsWith("/#") && setOpen(false)}
                        className="inline-block rounded-full border border-accent-strong px-3.5 py-1.5 text-accent-strong transition-colors hover:bg-accent-wash"
                      >
                        {l.label}
                      </SmartLink>
                    </li>
                  ))}
                </ul>
              )}
            </div>
          ))}
          {busy && <p className="self-start rounded-inner bg-accent-wash px-4 py-2.5 text-body">Thinking…</p>}
          {messages.length === 1 && (
            <ul className="mt-1 flex flex-col items-start gap-2">
              {chat.suggestions.map((s) => (
                <li key={s}>
                  <button type="button" onClick={() => void ask(s)} className="rounded-full border border-accent-strong px-4 py-2 text-left text-sm text-accent-strong transition-colors hover:bg-accent-wash">
                    {s}
                  </button>
                </li>
              ))}
            </ul>
          )}
        </div>
        <form onSubmit={submit} className="border-t border-ink/10 p-3">
          <div className="flex gap-2">
            <input ref={input} maxLength={500} aria-label={chat.placeholder} placeholder={chat.placeholder} autoComplete="off" className="h-12 min-w-0 grow rounded-full border border-ink/50 px-5 text-base placeholder:text-body" />
            <button type="submit" aria-label="Send" disabled={busy} className="grid size-12 shrink-0 place-items-center rounded-full bg-accent-strong text-white transition-colors hover:bg-accent-deep disabled:opacity-50">
              <Send aria-hidden className="size-5" />
            </button>
          </div>
          <p className="mt-2 px-2 text-xs text-body">{chat.disclaimer}</p>
        </form>
      </section>
    </aside>
  );
}
