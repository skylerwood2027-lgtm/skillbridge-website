// Counts taps and saves answers in the page-feedback Worker (C:\skillbridge\creator-flow\page-feedback).
// BaseLayout loads this on every page. What counts as a tap:
//   data-count="certs:animals.ebird-essentials"   page:item, on any link or button
//   a link to one of our PDF or Word files         files:<file name.pdf>
// A new page name also has to be in PAGES in the Worker.
import siteConfig from '../config.json';

type Data = { copied?: string; vote?: string; note?: string };
type Saved = { id: string; vote?: string; copied?: string[] };

function open(page: string) {
  // A random id for this browser on this page only, so a second tap changes the
  // first answer instead of adding one.
  const key = `sb-feedback-${page}`;
  let saved: Saved = { id: crypto.randomUUID() };
  try {
    saved = JSON.parse(localStorage.getItem(key) ?? 'null') ?? saved;
  } catch {}
  const keep = () => {
    try {
      localStorage.setItem(key, JSON.stringify(saved));
    } catch {}
  };
  keep();

  const post = async (data: Data) => {
    try {
      return (await fetch(siteConfig.feedbackUrl, { method: 'POST', keepalive: true, body: JSON.stringify({ id: saved.id, page, ...data }) })).ok;
    } catch {
      return false;
    }
  };
  // One at a time, so a quick change of answer can't arrive before the first one.
  let last = Promise.resolve(true);
  const send = (data: Data) => (last = last.then(() => post(data)));
  return {
    saved,
    keep,
    send,
    /** Counts a tap once per browser. */
    async tap(item: string) {
      if (saved.copied?.includes(item)) return;
      saved.copied = [...(saved.copied ?? []), item];
      keep();
      // Not in line behind other sends: the link may be leaving this page.
      if (await post({ copied: item })) return;
      saved.copied = saved.copied.filter((i) => i !== item);
      keep();
    },
  };
}

const pages = new Map<string, ReturnType<typeof open>>();
export function feedback(page: string) {
  if (!pages.has(page)) pages.set(page, open(page));
  return pages.get(page)!;
}

document.addEventListener('click', (e) => {
  const el = (e.target as Element).closest<HTMLElement>('[data-count], a[href]');
  const file = el instanceof HTMLAnchorElement && el.origin === location.origin && /\/([\w-]+\.(?:pdf|docx))$/i.exec(el.pathname);
  const [page, item] = el?.dataset.count?.split(':') ?? (file ? ['files', file[1].toLowerCase()] : []);
  if (page && item) feedback(page).tap(item);
});
