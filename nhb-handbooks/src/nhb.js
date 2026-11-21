/* NHB Handbook runtime: pixel sprites, running heads/feet, folios and TOC page numbers.
   Sprites are copied from the website (lib/pixel-sprites.ts) so the handbook shares its characters. */
(function () {
  const PALETTE = { "#": "#171717", Y: "#ffd000", g: "#b8b8b8", c: "#252525", w: "#f5f3ed", r: "#e5484d", i: "#f5f3ed", G: "#5f5c55" };

  const DINO_BODY = [
    "...........YYYYYY", "..........YYYYYYYY", ".........YYYYYYYYYYYY", "..........##########",
    ".........###########", ".........##w#########", ".........############", ".........############",
    ".........#######", ".........##########", "........#######", "#......########",
    "#.....##########", "##...##########.##", "###..#########..#", "##############",
    ".############", "..##########", "...########",
  ];
  const SPRITES = {
    dino: [...DINO_BODY, "....###.##", "....##...#", "....#....##", "....##"],
    dinoRun: [...DINO_BODY, "....##..###", "....#....#", "...##....#", ".........##"],
    cactus: ["...#", "..###", "..###", "#.###", "#.###.#", "#.###.#", "#####.#", "..#####", "..###", "..###", "..###", "..###"],
    saguaro: ["....##", "...####", "...####", "...####..#", "#..####.###", "##.####.###", "##.####.###", "##.#######", "#######", ".######", "...####", "...####", "...####", "...####", "...####", "...####"],
    cactusPair: ["...#.......#", "..###.....###", "#.###.#...###", "#.###.#.#.###.#", "#####.#.#.###.#", "..#####.#####.#", "..###.....#####", "..###.....###", "..###.....###", "..###.....###", "..###.....###"],
    ptero: ["......#", "......##", "......###", "......####", "......#####", "..##..######", ".#w##.#######", "################", "......#############", ".......########"],
    cloud: ["........gggg", "......gggggggg", "...gggggggggggggg", "gggggggggggggggggggggg"],
    cloudSmall: ["....ggg", "..ggggggg", "ggggggggggggg"],
    sun: ["....YYYY", "..YYYYYYYY", ".YYYYYYYYYY", ".YYYYYYYYYY", "YYYYYYYYYYYY", "YYYYYYYYYYYY", "YYYYYYYYYYYY", "YYYYYYYYYYYY", ".YYYYYYYYYY", ".YYYYYYYYYY", "..YYYYYYYY", "....YYYY"],
    wifiOff: ["..#######", ".#.......#", "#..#####..#", "..#.....#", "....###......r.r", "...#...#......r", "......#......r.r"],
    footprint: ["#.#.#", "#.#.#", ".###", ".###", "..#"],
  };

  function spriteSvg(rows, scale, colors, flip) {
    const pal = Object.assign({}, PALETTE, colors || {});
    const w = Math.max(...rows.map((r) => r.length));
    const h = rows.length;
    let rects = "";
    rows.forEach((row, y) => {
      let x = 0;
      while (x < row.length) {
        const ch = row[x];
        if (ch === "." || ch === " " || !pal[ch]) { x++; continue; }
        let len = 1;
        while (row[x + len] === ch) len++;
        rects += `<rect x="${x}" y="${y}" width="${len}" height="1" fill="${pal[ch]}"/>`;
        x += len;
      }
    });
    const g = flip ? `<g transform="translate(${w} 0) scale(-1 1)">${rects}</g>` : rects;
    return `<svg viewBox="0 0 ${w} ${h}" width="${w * scale}mm" height="${h * scale}mm" shape-rendering="crispEdges" aria-hidden="true">${g}</svg>`;
  }

  document.querySelectorAll("[data-sprite]").forEach((el) => {
    const rows = SPRITES[el.dataset.sprite];
    if (!rows) return;
    const scale = parseFloat(el.dataset.scale || "1");
    const colors = el.dataset.colors ? JSON.parse(el.dataset.colors) : null;
    el.classList.add("sprite");
    el.innerHTML = spriteSvg(rows, scale, colors, el.hasAttribute("data-flip"));
  });

  // Running heads, feet and folios
  const meta = document.body.dataset;
  const pages = [...document.querySelectorAll(".page")];
  let chapter = "";
  pages.forEach((page, i) => {
    const n = i + 1;
    page.dataset.n = n;
    if (page.dataset.chapter) chapter = page.dataset.chapter;
    if (page.classList.contains("bare")) return;
    const dark = page.classList.contains("dark");
    const logo = dark ? "logo-light.png" : "logo-ink.png";
    const head = document.createElement("div");
    head.className = "run-head";
    head.innerHTML = `<span class="brand"><img src="${logo}" alt="NHB"/><span>${meta.series}</span></span><span>${meta.module} · ${page.dataset.chapter || chapter}</span>`;
    const foot = document.createElement("div");
    foot.className = "run-foot";
    foot.innerHTML = `<span>needhelpbuilding.com</span><span class="folio">P.${String(n).padStart(2, "0")}</span>`;
    page.append(head, foot);
  });

  // TOC page numbers: <span class="pg" data-ref="id"></span>
  document.querySelectorAll("[data-ref]").forEach((el) => {
    const target = document.getElementById(el.dataset.ref);
    if (!target) { el.textContent = "??"; el.style.color = "red"; return; }
    const page = target.closest(".page");
    el.textContent = String(page.dataset.n).padStart(2, "0");
  });
  const total = document.querySelector("[data-total-pages]");
  if (total) total.textContent = pages.length;

  window.__nhbReady = true;
})();
