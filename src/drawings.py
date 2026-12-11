"""The site's vector drawings, in the brand's score language (brand/ai-maestro-brand.md, 7.1).

Staves are agents, notes are work, ties are messages, brass is you or a decision for you.
Every stroke has pathLength="1", so CSS can draw it in (see maestro.css, Motion).
Each drawing that would shrink too far on a phone has its own phone version (.only-phone).
"""


def d(s):
    return f' style="--d:{s:.2f}s"'


def mark(size=24, extra=""):
    return (f'<svg viewBox="0 0 200 200" width="{size}" height="{size}" aria-hidden="true"{extra}>'
            '<g stroke="#16140F" stroke-width="6" fill="none" stroke-linecap="round">'
            '<line x1="50" y1="80" x2="100" y2="60"/><line x1="100" y1="60" x2="150" y2="85"/>'
            '<line x1="50" y1="80" x2="70" y2="130"/><line x1="150" y1="85" x2="130" y2="140"/>'
            '<line x1="70" y1="130" x2="130" y2="140"/></g>'
            '<g fill="#16140F"><circle cx="50" cy="80" r="16"/><circle cx="150" cy="85" r="16"/>'
            '<circle cx="70" cy="130" r="14"/><circle cx="130" cy="140" r="14"/></g>'
            '<circle cx="100" cy="60" r="17" fill="#A07A3F"/></svg>')


def terminal(x, y, w, h, label, t):
    return (f'<g><rect class="ln draw" pathLength="1"{d(t)} x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/>'
            f'<path class="ln draw" pathLength="1"{d(t+.2)} d="M{x} {y+26} H{x+w}"/>'
            f'<path class="st draw" pathLength="1"{d(t+.4)} d="M{x+16} {y+54} H{x+w*.62:.0f}"/>'
            f'<path class="st draw" pathLength="1"{d(t+.5)} d="M{x+16} {y+74} H{x+w*.46:.0f}"/>'
            f'<path class="st draw" pathLength="1"{d(t+.6)} d="M{x+16} {y+94} H{x+w*.74:.0f}"/>'
            f'<text class="svg-mono rv"{d(t+.3)} x="{x+14}" y="{y+18}">{label}</text></g>')


def relay(phone=False):
    """Movement I: three terminals, and every message passes through you."""
    if phone:
        vb, (cx, cy) = "0 0 360 470", (180, 235)
        boxes = [(8, 8, 160, 116, "claude · api"), (192, 8, 160, 116, "codex · web"), (100, 346, 160, 116, "grok · ops")]
        ends = [(88, 124), (272, 124), (180, 346)]
        curve = lambda x, y: f"M{x} {y} C {x} {(y+cy)/2:.0f}, {cx} {(y+cy)/2:.0f}, {cx} {cy}"
        label = f'<text class="svg-serif rv"{d(1.8)} x="{cx+34}" y="{cy+6}">you</text>'
        cls = "only-phone"
    else:
        vb, (cx, cy) = "0 0 1120 400", (560, 200)
        boxes = [(20, 30, 200, 124, "claude · api"), (20, 236, 200, 124, "codex · web"), (900, 133, 200, 124, "grok · ops")]
        ends = [(220, 92), (220, 298), (900, 195)]
        curve = lambda x, y: (f"M{x} {y} C {400 if x < cx else 720} {y}, {420 if x < cx else 700} {cy}, {cx} {cy}")
        label = f'<text class="svg-serif rv"{d(1.8)} x="{cx}" y="{cy+54}" text-anchor="middle">you</text>'
        cls = "only-desk"
    out = [f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="Three agents in three terminals. Every message between them passes through you, in the middle.">']
    out += [terminal(*b, i * .15) for i, b in enumerate(boxes)]
    for i, (x, y) in enumerate(ends):
        pid = f"relay{'p' if phone else 'd'}{i}"
        out.append(f'<path id="{pid}" class="ln draw" pathLength="1"{d(.9+i*.15)} d="{curve(x, y)}"/>')
        # a note travels in to you, then back out: you relay every message
        out.append(f'<circle class="dot travel" r="3.5"{d(2.2)}><animateMotion dur="{2.4+i*.45:.2f}s" begin="{.4+i*.8:.1f}s" '
                   f'repeatCount="indefinite" keyPoints="0;1;0" keyTimes="0;.5;1" calcMode="spline" '
                   f'keySplines="0.45 0 0.55 1;0.45 0 0.55 1"><mpath href="#{pid}"/></animateMotion></circle>')
    out.append(f'<circle class="bst pop"{d(1.5)} cx="{cx}" cy="{cy}" r="22"/>')
    out.append(f'<circle class="bdot pop"{d(1.6)} cx="{cx}" cy="{cy}" r="9"/>')
    out.append(label)
    out.append('</svg>')
    return "".join(out)


def score():
    """Movement II: four staves. Agents message each other directly; one brass note waits for you."""
    names, y0, gap, x0, x1 = ["api", "web", "ops", "you"], 40, 84, 80, 760
    X = lambda x: round(x0 + (x - 90) * (x1 - x0) / 970)
    out = ['<svg viewBox="0 0 780 330" role="img" aria-label="A score with four lines: three agents and you. '
           'Messages tie the agent lines to each other. One brass note lands on your line: a decision for you.">']
    for i, n in enumerate(names):
        y = y0 + i * gap
        out.append(f'<text class="svg-mono rv" x="0" y="{y+5}" style="font-size:17px;--d:{.1*i:.2f}s">{n}</text>')
        out.append(f'<path class="{"bst" if n == "you" else "st"} draw" pathLength="1"{d(.12*i)} d="M{x0} {y} H{x1}"/>')
    for i, x in enumerate([300, 560, 820]):
        out.append(f'<path class="st draw" pathLength="1"{d(.6+i*.1)} d="M{X(x)} {y0-18} V{y0+3*gap+18}"/>')
    notes = [(150, 0), (240, 1), (360, 2), (430, 0), (520, 1), (620, 0), (700, 2), (760, 1), (880, 2), (960, 0), (1010, 1)]
    for i, (x, l) in enumerate(notes):
        out.append(f'<circle class="dot pop"{d(.9+i*.06)} cx="{X(x)}" cy="{y0+l*gap}" r="7"/>')
    ties = [(150, 0, 240, 1), (360, 2, 430, 0), (520, 1, 620, 0), (700, 2, 760, 1), (880, 2, 960, 0)]
    for i, (a, la, b, lb) in enumerate(ties):
        ya, yb = y0 + la * gap, y0 + lb * gap
        mx, my = (X(a) + X(b)) / 2, min(ya, yb) - 28
        out.append(f'<path id="tie{i}" class="ln draw" pathLength="1"{d(1.5+i*.15)} d="M{X(a)} {ya} Q {mx:.0f} {my} {X(b)} {yb}"/>')
    for i, t in enumerate([2, 4]):
        out.append(f'<circle class="dot travel" r="3.5"{d(2.6)}><animateMotion dur="1.8s" begin="{i*.9:.1f}s" repeatCount="indefinite" '
                   f'calcMode="spline" keyPoints="0;1" keyTimes="0;1" keySplines="0.45 0 0.55 1"><mpath href="#tie{t}"/></animateMotion></circle>')
    out.append(f'<path class="bst draw" pathLength="1"{d(2.4)} d="M{X(760)} {y0+gap} Q {X(800)} {y0+2.2*gap:.0f} {X(840)} {y0+3*gap}"/>')
    out.append(f'<circle class="bdot pop"{d(2.7)} cx="{X(840)}" cy="{y0+3*gap}" r="9"/>')
    out.append('</svg>')
    return "".join(out)


def hosts(phone=False):
    """Movement V: three machines as staves, and a message that crosses between them.
    On a phone the names sit above their lines, so the drawing keeps its size."""
    if phone:
        vb, x0, x1, y0, gap, lab = "0 0 360 300", 0, 360, 50, 100, lambda n, y: (0, y - 16)
        dots = lambda i: [70 + j * 110 + i * 20 for j in range(3)]
        tie, end = "M180 50 Q 250 80 255 150 T 278 250", (278, 250)
        cls, fs = "only-phone", 14
    else:
        vb, x0, x1, y0, gap, lab = "0 0 740 260", 150, 720, 40, 90, lambda n, y: (0, y + 5)
        dots = lambda i: [230 + j * 150 + i * 40 for j in range(3)]
        tie, end = "M380 40 Q 520 70 550 130 T 630 220", (630, 220)
        cls, fs = "only-desk", 15
    pid = "xhost" + ("p" if phone else "d")
    out = [f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="Three machines drawn as lines: a MacBook, a Linux server '
           'and a cloud VM. Agents sit on each line, and one message crosses from one machine to another.">']
    for i, n in enumerate(["MacBook", "Linux server", "Cloud VM"]):
        y = y0 + i * gap
        lx, ly = lab(n, y)
        out.append(f'<text class="svg-mono rv" x="{lx}" y="{ly}" style="font-size:{fs}px;--d:{i*.12:.2f}s">{n}</text>')
        out.append(f'<path class="st draw" pathLength="1"{d(i*.12)} d="M{x0} {y} H{x1}"/>')
        for j, x in enumerate(dots(i)):
            out.append(f'<circle class="dot pop"{d(.7+i*.15+j*.08)} cx="{x}" cy="{y}" r="6.5"/>')
    out.append(f'<path id="{pid}" class="ln draw" pathLength="1"{d(1.4)} d="{tie}"/>')
    out.append(f'<circle class="dot travel" r="3.5" style="--d:2.2s"><animateMotion dur="2.2s" repeatCount="indefinite" '
               f'calcMode="spline" keyPoints="0;1" keyTimes="0;1" keySplines="0.45 0 0.55 1"><mpath href="#{pid}"/></animateMotion></circle>')
    out.append(f'<circle class="bdot pop"{d(2.0)} cx="{end[0]}" cy="{end[1]}" r="8"/>')
    out.append('</svg>')
    return "".join(out)




def travel(pid, dur, begin=0, delay=2.4, back=False):
    """A small note that moves along a path, forever. Hidden with reduced motion."""
    kp = 'keyPoints="1;0"' if back else 'keyPoints="0;1"'
    return (f'<circle class="dot travel" r="3.5"{d(delay)}><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" '
            f'calcMode="spline" {kp} keyTimes="0;1" keySplines="0.45 0 0.55 1"><mpath href="#{pid}"/></animateMotion></circle>')


def phone_outline(x, y, w, h, t):
    return (f'<rect class="ln draw" pathLength="1"{d(t)} x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.16:.0f}"/>'
            f'<path class="st draw" pathLength="1"{d(t+.2)} d="M{x+w*.38:.0f} {y+14} H{x+w*.62:.0f}"/>')


def away(phone=False):
    """Phone page: the work stops at a question for you; it reaches your phone, and your answer lets it go on."""
    if phone:
        vb, x0, x1, ys, lx, fs = "0 0 360 470", 44, 360, (40, 96, 152), 0, 14
        before = [(70, 0), (100, 2), (126, 1)]
        q = (150, 96)
        ph = (125, 236, 110, 200)
        inner = (180, 318)
        ask = f"M150 96 C 150 190, 180 220, 180 318"
        ans = "M196 360 C 330 340, 320 150, 250 96"
        after = [(250, 1), (290, 0), (318, 2), (344, 1)]
        labels = [(170, 196, "a question"), (268, 262, "your answer")]
        cls = "only-phone"
    else:
        vb, x0, x1, ys, lx, fs = "0 0 1000 300", 70, 640, (60, 140, 220), 0, 15
        before = [(120, 0), (190, 2), (250, 1), (310, 0), (350, 2)]
        q = (400, 140)
        ph = (790, 30, 140, 240)
        inner = (860, 130)
        ask = "M400 140 C 560 140, 660 120, 860 130"
        ans = "M860 190 C 720 250, 600 140, 480 140"
        after = [(480, 1), (530, 0), (575, 2), (620, 1)]
        labels = [(560, 112, "a question"), (590, 238, "your answer")]
        cls = "only-desk"
    sfx = "p" if phone else "d"
    out = [f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="Three agents at work. One stops at a question for you. '
           'The question reaches your phone, you answer, and the work goes on.">']
    for i, (n, y) in enumerate(zip(["api", "web", "ops"], ys)):
        out.append(f'<text class="svg-mono rv" x="{lx}" y="{y+5}" style="font-size:{fs}px;--d:{i*.1:.2f}s">{n}</text>')
        out.append(f'<path class="st draw" pathLength="1"{d(i*.12)} d="M{x0} {y} H{x1}"/>')
    for i, (x, l) in enumerate(before):
        out.append(f'<circle class="dot pop"{d(.6+i*.08)} cx="{x}" cy="{ys[l]}" r="6.5"/>')
    out.append(f'<circle class="bst pop"{d(1.1)} cx="{q[0]}" cy="{q[1]}" r="13"/><circle class="bdot pop"{d(1.15)} cx="{q[0]}" cy="{q[1]}" r="6.5"/>')
    out.append(phone_outline(*ph, .3))
    out.append(f'<path id="ask{sfx}" class="bst draw" pathLength="1"{d(1.3)} d="{ask}"/>')
    out.append(f'<circle class="bdot pop"{d(2.2)} cx="{inner[0]}" cy="{inner[1]}" r="8"/>')
    out.append(f'<path id="ans{sfx}" class="ln draw" pathLength="1"{d(2.5)} d="{ans}"/>')
    for i, (x, l) in enumerate(after):
        out.append(f'<circle class="dot pop"{d(3.1+i*.1)} cx="{x}" cy="{ys[l]}" r="6.5"/>')
    for i, (x, y, t) in enumerate(labels):
        out.append(f'<text class="svg-serif rv" x="{x}" y="{y}" style="--d:{1.8+i*.9:.2f}s">{t}</text>')
    out.append(travel(f"ask{sfx}", 2.6, 0, 3.4))
    out.append(travel(f"ans{sfx}", 2.6, 1.3, 3.4))
    out.append('</svg>')
    return "".join(out)


def anatomy(phone=False):
    """Ecosystem page: one agent and its four parts. A line from 'talk' reaches a second agent."""
    parts = [("who", "Personality"), ("how", "Capabilities"), ("trust", "Identity"), ("talk", "Communication")]
    if phone:
        vb, c = "0 0 360 430", (180, 215)
        pos = [(70, 90), (70, 340), (290, 90), (290, 340)]
        lab = lambda i, x, y: (x, y - 46 if y < c[1] else y + 34, "middle")
        peer, cls = None, "only-phone"
    else:
        vb, c = "0 0 1000 340", (500, 170)
        pos = [(250, 70), (250, 270), (750, 70), (750, 270)]
        lab = lambda i, x, y: (x - 30, y + 5, "end") if x < c[0] else (x + 30, y + 5, "start")
        peer, cls = (960, 170), "only-desk"
    out = [f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="One agent in the middle, joined to its four parts: '
           'personality (who it is), capabilities (how it works), identity (trust) and communication (how it talks).">']
    for i, (x, y) in enumerate(pos):
        mx = (x + c[0]) / 2
        out.append(f'<path class="ln draw" pathLength="1"{d(.3+i*.15)} d="M{c[0]} {c[1]} C {mx:.0f} {c[1]}, {mx:.0f} {y}, {x} {y}"/>')
        out.append(f'<circle class="dot pop"{d(1.2+i*.15)} cx="{x}" cy="{y}" r="7"/>')
        tx, ty, anc = lab(i, x, y)
        k, n = parts[i]
        out.append(f'<text class="svg-mono rv" x="{tx}" y="{ty-12}" text-anchor="{anc}" style="--d:{1.4+i*.15:.2f}s">{k}</text>')
        out.append(f'<text class="svg-serif rv" x="{tx}" y="{ty+12}" text-anchor="{anc}" style="font-size:19px;--d:{1.45+i*.15:.2f}s">{n}</text>')
    if peer:
        out.append(f'<path id="peer" class="st draw" pathLength="1"{d(2.2)} d="M750 270 C 880 270, 900 170, {peer[0]} {peer[1]}"/>')
        out.append(f'<circle class="st pop"{d(2.6)} cx="{peer[0]}" cy="{peer[1]}" r="9"/>')
        out.append(travel("peer", 2.2, 0, 3))
    out.append(f'<circle class="ln pop"{d(.1)} cx="{c[0]}" cy="{c[1]}" r="22"/>')
    out.append(f'<circle class="dot pop"{d(.15)} cx="{c[0]}" cy="{c[1]}" r="11"/>')
    out.append('</svg>')
    return "".join(out)


def levels(phone=False):
    """Blog, World view post: island (an organization), building (a machine), room (the agents).
    Redrawn from the post's original figure in the site's line style; the labels are the post's own."""
    cols = [("1. Island", "an organization", "one building per machine"),
            ("2. Building", "one machine", "status bands on its front"),
            ("3. Room", "the agents", "at desks, standing, away, waving")]

    def island(cx, cy, s=1):
        return (f'<ellipse class="ln draw" pathLength="1" cx="{cx}" cy="{cy}" rx="{90*s:.0f}" ry="{30*s:.0f}"/>'
                f'<rect class="ln draw" pathLength="1"{d(.3)} x="{cx-45*s:.0f}" y="{cy-70*s:.0f}" width="{34*s:.0f}" height="{70*s:.0f}"/>'
                f'<rect class="ln draw" pathLength="1"{d(.4)} x="{cx-5*s:.0f}" y="{cy-48*s:.0f}" width="{30*s:.0f}" height="{48*s:.0f}"/>')

    def building(cx, cy, s=1):
        x, y, w, h = cx - 45 * s, cy - 55 * s, 90 * s, 110 * s
        return (f'<rect class="ln draw" pathLength="1"{d(.6)} x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}"/>'
                f'<path class="st draw" pathLength="1"{d(.9)} d="M{x+16*s:.0f} {y+62*s:.0f} H{x+w-16*s:.0f}"/>'
                f'<path class="st draw" pathLength="1"{d(1)} d="M{x+16*s:.0f} {y+80*s:.0f} H{x+w-16*s:.0f}"/>'
                f'<path class="st draw" pathLength="1"{d(1.1)} d="M{x+16*s:.0f} {y+98*s:.0f} H{x+w-16*s:.0f}"/>')

    def room(cx, cy, s=1):
        x, y, w, h = cx - 80 * s, cy - 50 * s, 160 * s, 100 * s
        out = f'<rect class="ln draw" pathLength="1"{d(1.2)} x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}"/>'
        dots = [(-50, 15), (-18, 15), (14, 15), (46, 15), (-30, -18), (20, -18)]
        for i, (dx, dy) in enumerate(dots):
            out += f'<circle class="dot pop"{d(1.6+i*.06)} cx="{cx+dx*s:.0f}" cy="{cy+dy*s:.0f}" r="{6*s:.1f}"/>'
        out += f'<circle class="bdot pop"{d(2)} cx="{cx:.0f}" cy="{cy+38*s:.0f}" r="{6.5*s:.1f}"/>'
        return out

    pics = [island, building, room]
    if phone:
        out = ['<svg class="only-phone" viewBox="0 0 360 540" role="img" aria-label="Three levels: an island is an organization, '
               'a building is a machine, a room holds the agents. One agent in the room, in brass, is waving for you.">']
        for i, ((t, sub, foot), pic) in enumerate(zip(cols, pics)):
            y = 20 + i * 180
            out.append(pic(90, y + 85, .8))
            out.append(f'<text class="svg-h" x="200" y="{y+55}">{t}</text><text class="svg-sans" x="200" y="{y+78}">{sub}</text>')
            words = foot.split(" ")
            half = (len(words) + 1) // 2 if len(foot) > 22 else len(words)
            out.append(f'<text class="svg-small" x="200" y="{y+108}">{" ".join(words[:half])}</text>')
            if half < len(words):
                out.append(f'<text class="svg-small" x="200" y="{y+126}">{" ".join(words[half:])}</text>')
        out.append('</svg>')
        return "".join(out)
    out = ['<svg class="only-desk" viewBox="0 0 760 260" role="img" aria-label="Three levels: an island is an organization, '
           'a building is a machine, a room holds the agents. One agent in the room, in brass, is waving for you.">']
    for i, ((t, sub, foot), pic, cx) in enumerate(zip(cols, pics, (120, 380, 640))):
        out.append(f'<text class="svg-h" x="{cx}" y="26" text-anchor="middle">{t}</text>')
        out.append(f'<text class="svg-sans" x="{cx}" y="48" text-anchor="middle">{sub}</text>')
        out.append(pic(cx, 150))
        out.append(f'<text class="svg-small" x="{cx}" y="244" text-anchor="middle">{foot}</text>')
    for x in (232, 492):
        out.append(f'<path class="st draw" pathLength="1"{d(.5)} d="M{x} 150 H{x+38} M{x+31} 144 L{x+38} 150 L{x+31} 156"/>')
    out.append('</svg>')
    return "".join(out)


def relations(phone=False):
    """Blog, World view post: arcs between organizations. The product draws them in amber, blue and violet;
    here they are told apart by line: solid for messages, dashed for shared cards, heavy for both."""
    if phone:
        vb, xs, cy, rx, ry, top = "0 0 360 300", (60, 180, 300), 140, 52, 22, 40
        leg = [(30, 222), (30, 250), (30, 278)]
        cls = "only-phone"
    else:
        vb, xs, cy, rx, ry, top = "0 0 760 200", (110, 380, 650), 120, 80, 30, 0
        leg = [(150, 186), (300, 186), (470, 186)]
        cls = "only-desk"
    a, b, c = xs
    out = [f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="Three organizations, joined by arcs. A solid line for messages, '
           'a dashed line for shared cards, a heavy line for both; the heavier the line, the more.">']
    for i, (x, n) in enumerate(zip(xs, "ABC")):
        out.append(f'<ellipse class="ln draw" pathLength="1"{d(i*.12)} cx="{x}" cy="{cy}" rx="{rx}" ry="{ry}"/>')
        out.append(f'<text class="svg-sans rv" x="{x}" y="{cy+5}" text-anchor="middle" style="--d:{.3+i*.1:.2f}s">Org {n}</text>')
    h = 70 if phone else 90
    out.append(f'<path class="ln draw" pathLength="1"{d(.8)} d="M{a+10} {cy-ry} Q {(a+b)/2:.0f} {cy-ry-h} {b-10} {cy-ry}"/>')
    out.append(f'<path class="st rv" style="stroke:var(--ink);stroke-dasharray:5 5;--d:1s" d="M{b+10} {cy-ry} Q {(b+c)/2:.0f} {cy-ry-h} {c-10} {cy-ry}"/>')
    out.append(f'<path class="ln draw" pathLength="1" style="stroke-width:3;--d:1.2s" d="M{a+20} {cy-ry-2} Q {b} {max(cy-ry-2.2*h, top-30)} {c-20} {cy-ry-2}"/>')
    styles = ['class="ln"', 'class="st" style="stroke:var(--ink);stroke-dasharray:5 5"', 'class="ln" style="stroke-width:3"']
    for (x, y), st, t in zip(leg, styles, ["messages", "shared cards", "both (thicker = more)"]):
        out.append(f'<path {st} d="M{x} {y-4} H{x+30}"/><text class="svg-small" x="{x+40}" y="{y+1}">{t}</text>')
    out.append('</svg>')
    return "".join(out)
