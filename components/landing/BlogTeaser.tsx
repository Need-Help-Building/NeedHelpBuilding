import Image from "next/image";
import SmartLink from "@/components/ui/SmartLink";
import { blog } from "@/content/home";
import { cn } from "@/lib/cn";
import { Container, PillLink, SectionTitle } from "./ui";

const date = new Intl.DateTimeFormat("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" });

type Post = (typeof blog.posts)[number];

function PostCard({ post, large }: { post: Post; large?: boolean }) {
  return (
    <article className={cn("group relative", !large && "grid grid-cols-[minmax(0,2fr)_minmax(0,3fr)] items-center gap-5 md:gap-6")}>
      <div className="overflow-hidden rounded-card">
        <Image
          src={post.cover}
          alt=""
          width={1200}
          height={750}
          sizes={large ? "(min-width: 1232px) 620px, (min-width: 1024px) 53vw, 100vw" : "(min-width: 1024px) 210px, 40vw"}
          className={cn("w-full object-cover transition-transform duration-500 group-hover:scale-[1.02]", large ? "aspect-[16/10]" : "aspect-square")}
        />
      </div>
      <div className={large ? "mt-6" : undefined}>
        <p className="text-sm text-body">
          <time dateTime={post.date}>{date.format(new Date(post.date))}</time>
          <span className="hidden sm:inline"> · {post.category}</span>
        </p>
        <h3 className={cn("mt-2 leading-snug tracking-[-0.01em]", large ? "text-2xl md:text-[28px]" : "text-[17px] md:text-xl")}>
          <SmartLink href={post.href} className="rounded-md transition-colors group-hover:text-accent-strong after:absolute after:inset-0 after:rounded-card">
            {post.title}
          </SmartLink>
        </h3>
        {large && <p className="mt-3 text-base leading-relaxed font-light text-body">{post.dek}</p>}
      </div>
    </article>
  );
}

export default function BlogTeaser() {
  const [lead, ...rest] = blog.posts;
  if (!lead) return null;
  return (
    <section id="insights" aria-labelledby="blog-title" className="pt-24 md:pt-32">
      <Container>
        <div className="flex flex-wrap items-center justify-between gap-5">
          <SectionTitle id="blog-title">{blog.title}</SectionTitle>
          <PillLink href={blog.all.href}>{blog.all.label}</PillLink>
        </div>
        <div className="mt-10 grid gap-10 md:mt-14 lg:grid-cols-[minmax(0,620fr)_minmax(0,500fr)] lg:gap-12">
          <PostCard post={lead} large />
          <div className="flex flex-col gap-8 lg:gap-10">
            {rest.map((p) => (
              <PostCard key={p.slug} post={p} />
            ))}
          </div>
        </div>
      </Container>
    </section>
  );
}
