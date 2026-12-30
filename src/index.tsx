import React, { CSSProperties as Style, ReactNode } from "react";
import {
  AbsoluteFill,
  Audio,
  Composition,
  Img,
  OffthreadVideo,
  Sequence,
  Freeze,
  staticFile as url,
  registerRoot,
  useCurrentFrame,
  delayRender,
  continueRender,
  cancelRender,
} from "remotion";
import timing from "../abadco/docs/timeline.json";
const ink = "#091c31",
  paper = "#fff5df",
  orange = "#ff943e",
  blue = "#89cde2";
const stop = "stop-further",
  fuel = "fuel-gauge",
  home = "sweets-home",
  all = "complex-one-stop",
  maj = ["majlis-friends", "majlis-guests", "majlis-wedding"],
  hotels = ["hotel-rest", "hotel-home"],
  road = ["road-start", "road-station"],
  sweet = "sweets-lahj";
const wait = delayRender("Noto");
Promise.all(
  ["Regular", "Bold"].map(async (n, i) => {
    const font = await new FontFace(
      "Noto",
      "url(" + url("fonts/NotoSansArabic-" + n + ".ttf") + ")",
      { weight: i ? "700" : "400" },
    ).load();
    document.fonts.add(font);
  }),
)
  .then(() => continueRender(wait))
  .catch(cancelRender);
const ease = (t: number, d = 14) => {
  const p = Math.max(0, Math.min(1, t / d));
  return p * p * (3 - 2 * p);
};
const box = (x: number, y: number, w: number, h: number): Style => ({
  position: "absolute",
  left: x - w / 2,
  top: y - h / 2,
  width: w,
  height: h,
});
const layer: Style = {
  position: "absolute",
  inset: 0,
  width: "100%",
  height: "100%",
};
const shadow = "0 21px 40px #00102055";
function at(
  x: number,
  y: number,
  w: number,
  h: number,
  child: ReactNode,
  style: Style = {},
) {
  return <div style={{ ...box(x, y, w, h), ...style }}>{child}</div>;
}
function txt(
  s: string,
  x: number,
  y: number,
  size: number,
  color = paper,
  t = 30,
  style: Style = {},
) {
  const a = ease(t, 12);
  return at(x, y + 32 * (1 - a), 1, 1, s, {
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    whiteSpace: "pre",
    textAlign: "center",
    direction: "rtl",
    fontWeight: 700,
    fontSize: size,
    lineHeight: 1.5,
    color,
    opacity: a,
    ...style,
  });
}
function pair(x: number, a: string, b: string, t: number, size = 86, y = 530) {
  return (
    <>
      {txt(a, x, y - 65, size, paper, t)}
      {txt(b, x, y + 78, size, orange, t - 5)}
    </>
  );
}
const pic = (s: string, style: Style = {}) => (
  <Img src={url(s)} style={{ ...layer, ...style }} />
);
function poster(
  name: string,
  x: number,
  y: number,
  w: number,
  t = 30,
  times: number[] = [],
  zoom = 1,
  style: Style = {},
) {
  const end = times.at(-1) ?? 0;
  return at(
    x,
    y,
    w,
    w * 1.25,
    times.length && t < end + 19 ? (
      <>
        {pic("layers/" + name + "/background.webp", {
          transform: "scale(" + zoom + ")",
        })}
        {times.map((start, i) => {
          const k = ease(t - start, 11);
          return k > 0 ? (
            <React.Fragment key={i}>
              {pic(
                "layers/" +
                  name +
                  "/" +
                  (i === times.length - 1 ? "footer" : "headline-" + (i + 1)) +
                  ".png",
                {
                  clipPath: "inset(0 0 0 " + (100 - k * 100) + "%)",
                  opacity: Math.min(1, k * 3),
                },
              )}
            </React.Fragment>
          ) : null;
        })}
        {t > end + 10 &&
          pic("posters/" + name + ".webp", { opacity: ease(t - end - 10, 9) })}
      </>
    ) : (
      pic("posters/" + name + ".webp")
    ),
    { overflow: "hidden", boxShadow: shadow, ...style },
  );
}
function video(
  name: string,
  start: number,
  offset: number,
  x = 525,
  freeze = false,
  w = 505,
) {
  const clip = (
    <OffthreadVideo
      muted
      src={url("footage/" + name + ".mp4")}
      trimBefore={offset}
      style={layer}
    />
  );
  return at(
    x,
    540,
    w,
    (w * 16) / 9,
    <Sequence from={start}>
      {freeze ? <Freeze frame={57}>{clip}</Freeze> : clip}
    </Sequence>,
    { boxShadow: shadow, overflow: "hidden" },
  );
}
function pin(x: number, y: number, w: number, color = orange) {
  return at(
    x,
    y,
    w,
    w * 1.4,
    <svg viewBox="0 0 100 140">
      <path
        d="M50 137 Q3 79 3 50 A47 47 0 1 1 97 50 Q97 79 50 137Z"
        fill={color}
      />
      <circle cx="50" cy="49" r="20" fill={ink} />
    </svg>,
  );
}
const icons = [
  "M9 54V10H34V54M5 54H38M14 17H29V30H14ZM35 35Q45 32 45 44T54 44V22L44 12M47 16V26H53",
  "M5 50V14M5 39H59V50M7 34H58Q58 20 44 20H26V34M13 29V21H20V29Z",
  "M13 27V20Q13 12 22 12H42Q51 12 51 20V27M6 46V29H16V37H48V29H58V46ZM13 46V52M51 46V52",
  "M6 47H58M10 40A22 22 0 0 1 54 40ZM32 17V11M28 11H36",
  "M10 28V53H54V28M5 27L12 11H52L59 27Q52 37 45 27Q38 37 32 27Q24 37 18 27Q12 37 5 27ZM26 52V39H38V52",
  "M7 30L32 8L57 30M13 27V54H51V27M28 53V38H37V53",
  "M8 18H56V55H8ZM8 29H56M20 11V23M44 11V23M17 38H24M30 38H37M43 38H49M17 46H24M30 46H37",
  "M7 22H57V54H7ZM23 22V13H41V22M17 23V54M47 23V54",
];
const icon = (i: number, x: number, y: number, w: number, color = orange) =>
  at(
    x,
    y,
    w,
    w,
    <svg viewBox="0 0 64 64">
      <path
        d={icons[i]}
        fill="none"
        stroke={color}
        strokeWidth="3"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
    </svg>,
  );
function opening(f: number) {
  const pull = ease(f - 113, 27),
    lift = ease(f - 250, 20);
  return (
    <>
      {pull > 0 &&
        at(
          1265,
          522,
          1000,
          800,
          <>
            {poster(all, 740, 290, 274)}
            {at(435, 320, 450, 180, pic("study/study-audience-table.png"), {
              transform: "rotate(-6deg)",
              boxShadow: shadow,
            })}
            {at(380, 522, 410, 6, null, { background: blue })}
            {pin(180, 477, 60)}
            {pin(580, 477, 60)}
          </>,
          {
            opacity: pull * (1 - lift),
            transform: "scale(" + (1.35 - 0.35 * pull) + ")",
          },
        )}
      {poster(
        stop,
        510 + pull * 45,
        540,
        710 - 175 * pull,
        f,
        [10, 25, 43],
        1,
        { opacity: 1 - lift },
      )}
      {!pull && (
        <>
          {txt("تنفيذ التصميم", 1340, 310, 57, blue, f + 8)}
          {at(
            1340,
            540,
            360,
            360,
            <svg viewBox="0 0 360 360">
              <circle
                cx="180"
                cy="180"
                r="168"
                stroke="#ffffff23"
                strokeWidth="7"
                fill="none"
              />
              <circle
                cx="180"
                cy="180"
                r="168"
                stroke={orange}
                strokeWidth="10"
                strokeLinecap="round"
                fill="none"
                pathLength="100"
                strokeDasharray={ease(f - 41, 32) * 25 + " 100"}
                transform="rotate(-90 180 180)"
              />
            </svg>,
          )}
          {txt(String(Math.round(15 * ease(f - 42, 30))), 1340, 542, 166)}
          {txt("دقيقة", 1340, 798, 60, orange, f - 61)}
        </>
      )}
      {f >= 113 &&
        f < 250 &&
        txt(
          f < 214 ? "ماذا أصمّم؟" : "يوم كامل",
          1320,
          815,
          90,
          orange,
          f < 214 ? f - 113 : f - 214,
        )}
      {f >= 250 && pin(461 + 499 * lift, 548, 220 - 80 * lift)}
    </>
  );
}
function services(f: number) {
  if (f < 371)
    return (
      <>
        {video("field-station-day", 284, 144)}
        {at(1310, 320, 155, 221, pic("brand/abadco-logo.png"), {
          background: "white",
          outline: "18px solid white",
          opacity: ease(f - 284),
        })}
        {pair(1310, "مجمع عبادكو", "محافظة لحج", f - 305, 87, 642)}
      </>
    );
  return (
    <>
      {txt(
        f < 522 ? "مجمع واحد" : "لكل خدمة جمهورها",
        960,
        274,
        93,
        paper,
        f < 522 ? f - 365 : f - 522,
      )}
      {["محطة وقود", "فندق", "مجالس", "مطعم", "محلات"].map((s, i) => {
        const x = 1620 - i * 330,
          t = f - [392, 419, 437, 457, 478][i],
          a = ease(t);
        return (
          <React.Fragment key={s}>
            {at(x, 523, 176, 176, icon(i, 88, 88, 108), {
              borderRadius: 95,
              background: "#18374c",
              opacity: a,
              transform: "scale(" + (0.6 + 0.4 * a) + ")",
            })}
            {txt(s, x, 690, 49, paper, t)}
            {txt(
              ["تزوّد", "راحة", "لقاء", "استثمار", "تسوّق"][i],
              x,
              826,
              40,
              blue,
              f - 551 - i * 9,
            )}
          </React.Fragment>
        );
      })}
    </>
  );
}
function mapScene(f: number) {
  if (f >= 742 && f < 827)
    return (
      <>
        {video("field-station-day", 742, 104)}
        {pair(1320, "على الخط العام", "المسافرون", f - 742)}
      </>
    );
  if (f >= 1081 && f < 1148)
    return (
      <>
        {pin(960, 350, 135)}
        {txt("ما الذي يدفعه للتوقّف؟", 960, 635, 98, paper, f - 1081)}
      </>
    );
  const nodes = [654, 827, 878, 921, 1000, 1148, 1273, 1331, 1407, 1490, 1604];
  const n = nodes.filter((a) => a <= f).length - 1,
    t = f - nodes[n],
    p = ease(t, [83, 50, 80, 79, 79, 90, 55, 72, 76, 89, 60][n]);
  const houses = n >= 5;
  const x =
    n === 4
      ? 915 + p * 700
      : n === 8
        ? 1640 - 1180 * p
        : n === 9
          ? 475 + 815 * p
          : 1640 - (n === 3 ? 460 : 1350) * p;
  const y =
    n === 8
      ? 653 - 191 * Math.max(0, 1 - ((x - 1300) / 210) ** 2)
      : n === 9
        ? 278 + 182 * p
        : 653;
  return (
    <>
      {txt(
        [
          "من عدن إلى لحج",
          "المسافرون",
          "لكن…",
          "بداية الرحلة",
          "قرب الوصول",
          "كيف نجذب أهل المنطقة؟",
          "ثلاث فئات",
          "العابر",
          "المتوقّف",
          "القاصد",
          "كيف نستقطب كل فئة؟",
        ][n],
        960,
        171,
        73,
        paper,
        t,
      )}
      {at(
        960,
        540,
        1920,
        1080,
        <svg width="1920" height="1080">
          <path
            d="M235 653H1685"
            stroke="#29485b"
            strokeWidth="90"
            strokeLinecap="round"
          />
          <path
            d="M235 653H1685"
            stroke={paper}
            strokeOpacity=".6"
            strokeWidth="4"
            strokeDasharray="32 24"
          />
          <path
            d="M1090 652Q1300 270 1510 652"
            fill="none"
            stroke={orange}
            strokeWidth={n === 8 || n === 10 ? 13 : 5}
          />
          {houses &&
            [475, 790, 1600].map((v, i) => (
              <path
                key={i}
                d={"M" + v + " 278L1290 460"}
                stroke={blue}
                strokeWidth="6"
                pathLength="1"
                strokeDasharray={(n === 5 ? ease(t - i * 10, 55) : 1) + " 1"}
                fill="none"
              />
            ))}
        </svg>,
      )}
      {houses &&
        [475, 790, 1600].map((v) => (
          <React.Fragment key={v}>{icon(5, v, 278, 72, blue)}</React.Fragment>
        ))}
      {pin(1290, 404, 87)}
      {txt("عبادكو", 1290, 288, 42, orange)}
      {txt("عدن", 1630, 785, 55)}
      {txt("لحج", 290, 785, 55)}
      {![2, 5, 6, 10].includes(n) &&
        at(
          x,
          y,
          110,
          52,
          <svg viewBox="0 0 110 52">
            <rect width="110" height="52" rx="18" fill={orange} />
            <path d="M24 6H83L75 46H26Z" fill={ink} />
            <rect x="38" y="4" width="26" height="44" fill={orange} />
          </svg>,
          { transform: "rotate(" + (n === 9 ? 12 : 0) + "deg)" },
        )}
      {n >= 6 &&
        ["العابر", "المتوقّف", "القاصد"].map((s, i) => (
          <React.Fragment key={s}>
            {txt(
              s,
              1360 - i * 400,
              905,
              47,
              n === i + 7 || n === 10 ? orange : blue,
              n === 6 ? t - i * 9 : 30,
            )}
          </React.Fragment>
        ))}
      {n < 6 && txt("رسم توضيحي", 960, 932, 30, blue)}
    </>
  );
}
function study(f: number) {
  if (f < 1789)
    return (
      <>
        {f < 1732
          ? video("field-station-night", 1673, 15)
          : video("field-sweets", 1732, 5)}
        {pair(
          1325,
          "تجربة العميل",
          f < 1732 ? "زيارة ميدانية" : "جمع الملاحظات",
          f < 1732 ? f - 1673 : f - 1732,
          79,
        )}
      </>
    );
  const table = f >= 1843,
    t = f - (table ? 1843 : 1789),
    a = ease(f - 1931, 20);
  return (
    <>
      {txt("الدراسة التسويقية", 960, 190, 66, orange, f - 1789)}
      {at(
        960 - 1350 * a,
        575,
        1420,
        (1420 * (table ? 525 : 255)) / 1310,
        pic("study/study-" + (table ? "audience-table" : "title") + ".png"),
        {
          boxShadow: shadow,
          transform: "scale(" + (0.91 + 0.12 * ease(t, 76)) + ")",
          opacity: 1 - a,
        },
      )}
      {f >= 1931 &&
        txt("الإعلانات", 960 + 950 * (1 - a), 545, 154, paper, f - 1931)}
    </>
  );
}
function restaurant(f: number) {
  const i =
    [1981, 2038, 2102, 2158, 2225, 2291].filter((v) => f >= v).length - 1;
  const start = [1981, 2038, 2102, 2158, 2225, 2291][i],
    t = f - start;
  return (
    <>
      {i < 3
        ? video("restaurant-ad", 1981, 0, 510, i > 0)
        : video("restaurant-ad", start, [0, 0, 0, 349, 436, 544][i], 510)}
      {icon(i < 2 ? 3 : 4, 1305, 285, 128, blue)}
      {pair(
        1305,
        [
          "إعلان المطعم",
          "هل أستهدف",
          "المطعم",
          "الجمهور المستهدف",
          "ما الذي يهمّ",
          "إطلالة على",
        ][i],
        [
          "من نخاطب؟",
          "الزبائن؟",
          "للإيجار",
          "أصحاب المطاعم والمستثمرين",
          "المستثمر؟",
          "الخط العام",
        ][i],
        t,
        i === 3 ? 60 : 88,
        570,
      )}
      {i === 1 &&
        at(1305, 648, 460 * ease(t - 18), 9, null, {
          background: orange,
          transform: "rotate(-8deg)",
        })}
    </>
  );
}
function gallery(names: string[], t: number, w: number, y = 535, raw = false) {
  return names.map((s, i) => {
    const a = ease(t - i * 3, 16),
      x = 960 + ((names.length - 1) / 2 - i) * (w + 38);
    return (
      <React.Fragment key={s}>
        {poster(
          s,
          x,
          y + 55 * (1 - a),
          w * (0.92 + 0.06 * a + 0.02 * ease(t, 60)),
          0,
          raw ? [100] : [],
          1,
          { opacity: a },
        )}
      </React.Fragment>
    );
  });
}
function majlis(f: number) {
  if (f < 2653) {
    const a = ease(f - 2462, 18);
    return (
      <>
        {at(
          1370,
          535,
          695,
          620,
          <>
            {icon(2, 348, 167, 150)}
            {txt("جلسة خاصة", 348, 342, 69)}
            {txt("لماذا يدفع العميل؟", 348, 491, 56, orange, f - 2533)}
          </>,
          { border: "3px solid #375467" },
        )}
        {a < 1 &&
          at(
            550,
            535,
            695,
            620,
            <>
              {txt("المنافس", 348, 185, 62, ink, f - 2365)}
              {txt("مجانًا", 348, 365, 104, ink, f - 2424)}
            </>,
            { background: paper, opacity: 1 - a },
          )}
        {a > 0 && (
          <>
            {poster(maj[0], 550, 470, 520, 0, [1], 1, { opacity: a })}
            {txt("مجلس صاحبك", 550, 884, 60, orange, f - 2462)}
          </>
        )}
      </>
    );
  }
  const labels = ["لقاء الأصدقاء", "استقبال الضيوف", "ليلة العمر"];
  if (f < 2750)
    return (
      <>
        {txt("متى نحتاج إلى مكان خاص؟", 960, 192, 69, paper, f - 2647)}
        {gallery(maj, f - 2662, 400, 550, true)}
        {labels.map((s, i) => (
          <React.Fragment key={s}>
            {txt(s, 1398 - 438 * i, 890, 42, blue, f - 2690 - i * 10)}
          </React.Fragment>
        ))}
      </>
    );
  if (f >= 3001)
    return (
      <>
        {gallery(maj, f - 2998, 507, 465)}
        {["نفس المجلس", "ثلاث مناسبات", "ثلاث رسائل"].map((s, i) => (
          <React.Fragment key={s}>
            {txt(
              s,
              1505 - i * 545,
              900,
              55,
              i === 2 ? orange : paper,
              f - 3001 - i * 27,
            )}
          </React.Fragment>
        ))}
      </>
    );
  const i = f < 2843 ? 0 : f < 2910 ? 1 : 2,
    t = f - [2750, 2843, 2910][i];
  return (
    <>
      {poster(maj[i], 525, 540, 706, t, [13, 34], 1 + 0.05 * (1 - ease(t, 13)))}
      {txt("٠" + ["١", "٢", "٣"][i], 1350, 353, 142, orange, t)}
      {txt(labels[i], 1350, 562, 81, paper, t - 5)}
      {[0, 1, 2].map((j) => (
        <React.Fragment key={j}>
          {at(1510 - j * 160, 730, 140, 7, null, {
            background: j === i ? orange : "#345169",
          })}
        </React.Fragment>
      ))}
    </>
  );
}
function sweets(f: number) {
  if (f < 3186)
    return (
      <>
        {video("field-sweets", 3095, 100)}
        {icon(7, 1320, 277, 129, blue)}
        {pair(1320, "ما علاقة الحلويات", "بالسفر؟", f - 3110, 78, 575)}
      </>
    );
  const zoom =
    1 +
    0.1 * ease(f - 3186, 104) +
    0.25 * ease(f - 3303, 13) -
    0.35 * ease(f - 3329, 14);
  return (
    <>
      {poster(home, 527, 540, 714, f, [3347, 3373], zoom)}
      {f < 3329
        ? pair(
            1330,
            "لحظة العودة",
            f < 3285 ? "إلى البيت" : "إيش جبت لي؟",
            f - 3186,
          )
        : pair(1330, "من سؤال صغير", "إلى عبارة إعلانية", f - 3329, 74)}
    </>
  );
}
function gauge(f: number) {
  const z = ease(f - 3532, 22) * (1 - ease(f - 3604, 13)),
    a = ease(f - 3617, 12) * (1 - ease(f - 3705, 10));
  return (
    <>
      {poster(f < 3440 ? home : fuel, 532, 540, 707, f, [3490, 3512], 1, {
        opacity: 1 - z,
      })}
      {z > 0 &&
        at(
          532,
          540,
          840,
          840,
          <>
            {at(488, 318, 1260, 1575, pic("layers/fuel-gauge/background.webp"))}
            {[
              [198, 518],
              [507, 717],
            ].map(([x, y], i) => (
              <React.Fragment key={i}>
                {at(x, y, 137, 137, null, {
                  border: "5px solid " + paper,
                  borderRadius: 90,
                  opacity: ease(f - 3551 - i * 31),
                })}
              </React.Fragment>
            ))}
          </>,
          { overflow: "hidden", borderRadius: 420, opacity: z },
        )}
      {!a &&
        f < 3617 &&
        (f < 3487 ? (
          pair(1340, "وراء كل تفصيل", "قرار", f - 3402, 79)
        ) : f < 3532 ? (
          pair(1340, "إعلان", "محطة الوقود", f - 3487)
        ) : (
          <>
            {txt("الخط الأحمر", 1340, 450, 80, orange, f - 3540)}
            {txt("لمبة الوقود", 1340, 600, 80, paper, f - 3580)}
          </>
        ))}
      {a > 0 &&
        at(
          1350,
          540,
          726,
          780,
          <>
            {txt("افتراض", 363, 100, 50, blue)}
            {at(
              363,
              363,
              550,
              340,
              <svg viewBox="0 0 550 340">
                <path
                  d="M40 290A235 235 0 0 1 510 290"
                  stroke={blue}
                  strokeWidth="25"
                  fill="none"
                  strokeDasharray="5 12"
                />
                <path
                  d="M275 290L70 290"
                  stroke={orange}
                  strokeWidth="14"
                  strokeLinecap="round"
                  transform={"rotate(" + 165 * ease(f - 3619, 32) + " 275 290)"}
                />
                <circle cx="275" cy="290" r="23" fill={paper} />
              </svg>,
            )}
            {txt("خزان ممتلئ", 363, 565, 58)}
            {txt("هل يبقى التأثير نفسه؟", 363, 683, 50, orange, f - 3661)}
          </>,
          { border: "3px dashed " + blue, opacity: a },
        )}
      {f >= 3714 && txt("أكيد لا", 1340, 540, 100, orange)}
    </>
  );
}
function work(f: number) {
  if (f < 3799)
    return (
      <>
        {txt("بقية الخدمات", 960, 250, 78, paper, f - 3726)}
        {gallery([...hotels, sweet, ...road], f - 3718, 305, 613)}
      </>
    );
  if (f < 3900)
    return (
      <>
        {gallery([...maj, ...hotels, home], f - 3791, 245, 293)}
        {gallery([sweet, ...road, fuel, stop, all], f - 3795, 245, 660)}
        {txt("رسائل مختلفة تحت هوية واحدة", 960, 929, 49, orange, f - 3821)}
      </>
    );
  if (f < 4093)
    return (
      <>
        {poster(
          all,
          960 + 435 * (1 - ease(f - 3900, 36)),
          540,
          720,
          f,
          [4013, 4057, 4067, 4079],
        )}
        {at(
          960,
          540,
          1920,
          1080,
          <>
            {txt("عبارة واحدة", 454, 537, 67)}
            {txt("تجمع الخدمات", 1470, 537, 67, orange)}
          </>,
          { opacity: ease(f - 3925) * (1 - ease(f - 3998)) },
        )}
      </>
    );
  const i = Math.floor((f - 4093) / 60),
    t = (f - 4093) % 60;
  return (
    <>
      {gallery(
        [maj, [...hotels, home, sweet], [fuel, stop, ...road], [all]][i],
        t + 5,
        [550, 395, 395, 718][i],
      )}
    </>
  );
}
function finish(f: number) {
  if (f < 4476)
    return (
      <>
        {poster(stop, 510, 540, 710)}
        {f < 4390
          ? pair(1340, "تتذكّروا", "هذا التصميم؟", f - 4333)
          : ["فهم الواقع", "دراسة الجمهور", "تصميم الرسالة"].map((s, i) => (
              <React.Fragment key={s}>
                {txt(
                  s,
                  1340,
                  337 + i * 198,
                  75,
                  i === 2 ? orange : paper,
                  f - 4390 - i * 25,
                )}
              </React.Fragment>
            ))}
      </>
    );
  const name = "عبدالله الوحيشي",
    role = "طالب تسويق رقمي ومصمم وصانع محتوى إعلاني.";
  if (f >= 4804 && f < 5049) {
    const message = "يا عبدالله معي مشروع كذا وكذا، هل أنت فاضي؟".slice(
      0,
      Math.max(0, Math.ceil((f - 4869) * 0.68)),
    );
    return (
      <>
        {at(
          544,
          540,
          580,
          870,
          <>
            {at(290, 60, 100, 11, null, { background: ink, borderRadius: 15 })}
            {txt("عبدالله الوحيشي", 290, 152, 44, ink)}
            {at(290, 682 - ease(f - 4929) * 312, 472, 174, message, {
              color: ink,
              fontSize: 35,
              fontWeight: 700,
              padding: 20,
              boxSizing: "border-box",
              direction: "rtl",
              background: "#bce7db",
              borderRadius: 25,
            })}
          </>,
          {
            border: "12px solid #61798d",
            borderRadius: 67,
            background: paper,
            transform: "translateY(" + 80 * (1 - ease(f - 4804)) + "px)",
          },
        )}
        {f < 4940
          ? pair(1335, "تواصل معي", "على واتساب", f - 4804)
          : ["نفهم مشروعك", "نحدّد احتياجك", "ننفّذ"].map((s, i) => (
              <React.Fragment key={s}>
                {txt(
                  s,
                  1340,
                  345 + i * 188,
                  77,
                  i === 2 ? orange : paper,
                  f - 4940 - 29 * i,
                )}
              </React.Fragment>
            ))}
      </>
    );
  }
  const hold = f >= 5049;
  return (
    <>
      {at(1450, 540, 676, 676, pic("brand/abdullah-portrait.webp"), {
        boxShadow: shadow,
        opacity: hold ? 1 : ease(f - 4476),
        borderBottom: "12px solid " + orange,
      })}
      {hold ? (
        <>
          {txt(name, 592, 192, 83)}
          {txt(role, 592, 303, 37, blue, 20, { fontWeight: 400 })}
          {at(592, 557, 378, 378, pic("brand/abdullah-whatsapp-qr.png"), {
            background: "white",
          })}
          {txt("واتساب", 592, 816, 43, orange)}
          {txt("+967 772 975 212", 592, 912, 74, paper, 30, {
            direction: "ltr",
            fontFamily: "Arial",
          })}
        </>
      ) : f < 4587 ? (
        <>
          {txt(name, 585, 406, 95, paper, f - 4476)}
          {txt(
            "طالب تسويق رقمي ومصمم\nوصانع محتوى إعلاني.",
            585,
            627,
            55,
            blue,
            f - 4500,
          )}
        </>
      ) : f < 4729 ? (
        <>
          {icon(6, 580, 311, 145)}
          {pair(580, "إعلان واحد", "أو محتوى مستمر", f - 4601, 80, 608)}
        </>
      ) : (
        pair(580, "البداية من", "فهم مشروعك", f - 4729)
      )}
    </>
  );
}
function scene(f: number) {
  return f < 284
    ? opening(f)
    : f < 654
      ? services(f)
      : f < 1673
        ? mapScene(f)
        : f < 1981
          ? study(f)
          : f < 2365
            ? restaurant(f)
            : f < 3095
              ? majlis(f)
              : f < 3402
                ? sweets(f)
                : f < 3726
                  ? gauge(f)
                  : f < 4333
                    ? work(f)
                    : finish(f);
}
function Movie() {
  const f = useCurrentFrame(),
    ch = timing.chapters.find((c) => f < c.endFrameExclusive)!;
  const cuts = [
    284, 371, 654, 742, 827, 1081, 1148, 1673, 1789, 1981, 2365, 2653, 2750,
    2843, 2910, 3001, 3095, 3186, 3440, 3726, 3799, 3900, 4093, 4153, 4213,
    4273, 4333, 4476, 4804,
  ];
  const d = cuts.find((c) => f >= c && f - c < 12);
  return (
    <AbsoluteFill
      style={{
        background:
          "radial-gradient(ellipse at 25% 37%,#1a3d54,#091c31 65%,#051322)",
        fontFamily: "Noto",
      }}
    >
      <Audio src={url("mix.wav")} />
      {f < 5049 && (f < 4093 || f >= 4333) && (
        <>
          {at(1682, 100, 310, 3, null, { background: "#ffffff30" })}
          {at(1837 - (155 * f) / 5199, 100, (310 * f) / 5199, 4, null, {
            background: orange,
          })}
          {txt(String(ch.chapter).padStart(2, "0"), 125, 109, 32, blue)}
        </>
      )}
      {scene(f)}
      {d && (
        <AbsoluteFill
          style={{
            background:
              "radial-gradient(ellipse at 25% 37%,#1a3d54,#091c31 65%,#051322)",
            opacity: 1 - ease(f - d + 1, 12),
          }}
        >
          <Freeze frame={d - 1}>{scene(d - 1)}</Freeze>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
}
registerRoot(() => (
  <Composition
    id="Abadco"
    component={Movie}
    width={1920}
    height={1080}
    fps={30}
    durationInFrames={5199}
  />
));
