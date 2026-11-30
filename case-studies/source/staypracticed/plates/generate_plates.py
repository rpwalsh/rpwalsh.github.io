"""StayPracticed source-grounded architectural plates.

Run this file to regenerate SVG originals, PNG inspection copies and vector PDFs.
All labels use horizontal, ordinary type; perspective describes logical structure.
"""

from draft import Draft, INK, TEAL, GREY, PALE, PAPER, plane, project, cut_wall


def arrow(d, x1, y1, x2, y2, color=TEAL, width=1.6):
    from math import atan2, cos, sin
    d.line(x1, y1, x2, y2, color, width, pencil=False)
    a = atan2(y2 - y1, x2 - x1)
    for da in (-.46, .46):
        d.line(x2, y2, x2 - 9 * cos(a + da), y2 - 9 * sin(a + da), color, width, pencil=False)


def label(d, x, y, value, color=INK, weight=400):
    d.text(x, y, value, 20, color, weight, halo=True)


def rules(d, x, y, width, values, leading=30, color=INK):
    for i, value in enumerate(values):
        d.text(x, y + i * leading, value, 20, color)
        if i < len(values) - 1:
            d.line(x, y + i * leading + 11, x + width, y + i * leading + 11, GREY, .45, pencil=False)


def local_control():
    d = Draft("StayPracticed: local practice and hosted control", 500)
    d.title("STAYPRACTICED · LOCAL PRACTICE AND HOSTED CONTROL")
    d.text(43, 76, "LOCAL LEARNER CHAMBER", 23, TEAL, 600)
    d.text(752, 76, "CLOUDFLARE", 23, TEAL, 600)

    # The local workbench is cut open. Its tall left cut face and short front
    # ledger make the learner-owned data visible rather than drawing a server box.
    floor = [(43, 304), (554, 304), (628, 260), (117, 260)]
    d.polygon(floor, "#edf2eb", width=1.8)
    d.polygon([(43, 304), (554, 304), (554, 326), (43, 326)], "url(#section-hatch)", width=1.4)
    d.polygon([(554, 304), (628, 260), (628, 282), (554, 326)], "#eef0e9", width=1.3)
    d.polygon([(43, 112), (55, 105), (55, 302), (43, 309)], "url(#section-hatch)", width=1.7)
    d.line(43, 112, 554, 112, INK, 1.8)
    d.line(43, 105, 554, 105, GREY, .55)
    d.line(554, 112, 628, 68, GREY, .7)
    d.line(628, 68, 628, 282, GREY, .7, dash="4 7", pencil=False)

    # Two readable working surfaces share a single local execution datum.
    d.text(69, 147, "Working files", 23, INK, 600)
    rules(d, 69, 183, 201, ["Editable source", "Drafts and evidence"], 32)
    d.text(318, 147, "LanguageRuntime", 23, INK, 600)
    rules(d, 318, 183, 274, ["Browser worker", "or local native process"], 32)
    d.line(286, 130, 286, 237, GREY, .8)
    d.line(77, 264, 541, 264, TEAL, 1.6)
    d.text(81, 291, "Execution stays on the learner’s machine", 20, TEAL, 600)

    # A front section exposes the durable local record rather than another layer
    # of vague architecture boxes.
    cut_wall(d, 43, 354, 583, 69, depth=12)
    d.text(62, 381, "Local ProgressStore", 22, INK, 600)
    d.text(62, 410, "Source · attempts · mastery · reviews", 20)

    # Hosted control is deliberately smaller and has named responsibilities.
    # It does not contain an execution aperture.
    d.polygon([(737, 111), (1015, 111), (1031, 95), (753, 95)], PALE, width=1.4)
    d.polygon([(1015, 111), (1031, 95), (1031, 420), (1015, 436)], "url(#section-hatch)", width=1.4)
    d.line(737, 111, 737, 436, INK, 1.7)
    d.line(737, 436, 1015, 436, INK, 1.7)
    d.text(756, 145, "Accounts and access", 21, INK, 600)
    d.lines(756, 176, ["Billing and ownership", "Signed content delivery"], 20, 30)
    d.line(751, 222, 1002, 222, GREY, .8)
    d.text(756, 254, "D1", 22, TEAL, 600)
    d.lines(756, 285, ["Account records", "Bounded sync evidence"], 20, 30)
    d.line(751, 333, 1002, 333, GREY, .8)
    d.text(756, 367, "R2", 22, TEAL, 600)
    d.text(756, 398, "Private curriculum packs", 20)

    # The split is a trust/data boundary, not an air-gap claim.
    d.line(680, 106, 680, 424, GREY, .85, dash="5 7", pencil=False)
    arrow(d, 711, 242, 650, 242)
    arrow(d, 650, 291, 711, 291)
    d.text(680, 223, "content", 20, TEAL, anchor="middle", halo=True)
    d.text(680, 324, "evidence", 20, TEAL, anchor="middle", halo=True)
    d.text(43, 478, "Source execution stays local. Cloudflare handles accounts, access and selected exchanges.", 20, GREY)
    return d.save("local-control-section")


def offline_transfer():
    d = Draft("StayPracticed: offline update envelope and physical transfer")
    d.title("OFFLINE UPDATE · REQUEST AND SEALED RETURN ENVELOPE")
    d.text(28, 77, "OFFLINE WORKSTATION", 22, TEAL, 600)
    d.text(727, 77, "CONNECTED SESSION", 22, TEAL, 600)

    # Open workstation section. Local key material is drawn as a retained
    # foundation, distinct from the exported public request above it.
    d.polygon([(28, 110), (40, 101), (40, 291), (28, 300)], "url(#section-hatch)", width=1.5)
    d.line(28, 110, 304, 110, INK, 1.6)
    d.text(49, 145, "Export public request", 21, INK, 600)
    d.lines(49, 178, ["Device · versions · hash", "Public key · nonce"], 20, 30)
    d.line(47, 226, 303, 226, GREY, .65)
    d.lines(49, 258, ["Private key stays local", "OS-protected storage"], 20, 30)
    d.line(28, 300, 304, 300, INK, 1.7)
    d.line(28, 307, 304, 307, GREY, .6)

    # A single file crosses the deliberate break; there is no network line.
    d.text(493, 114, "Request file", 20, TEAL, 600, anchor="middle")
    arrow(d, 322, 135, 710, 135)
    d.text(493, 162, "No code or bearer token", 20, GREY, anchor="middle")
    for x in (339, 699):
        d.path(f"M{x} 94l-6 10 10 14-10 14 10 14-10 14 6 10", stroke=GREY, width=.85)

    # Exploded return envelope: the actual signed manifest, encrypted delivery
    # and signed lease are different constituents, never three network services.
    bottom = plane(d, (378, 333), 245, 104, 13, fill="#f0f3ec", rows=2)
    middle = plane(d, (378, 270), 245, 104, 13, fill=PAPER, rows=3)
    top = plane(d, (378, 207), 245, 104, 10, fill=PALE, rows=2)
    for i in (0, 1, 2, 3):
        d.datum(*bottom[i], *top[i])
    label(d, 410, 214, "Signed manifest", TEAL, 600)
    label(d, 410, 277, "Encrypted delivery", INK, 600)
    label(d, 410, 340, "Signed lease", TEAL, 600)

    # Each material has its actual verification boundary called out.
    d.text(727, 116, "Active Pro account", 21, INK, 600)
    d.text(727, 147, "Eligible content", 20)
    d.leader([(650, 202), (708, 202), (719, 196)])
    d.text(740, 201, "Ed25519 + SHA-256", 20)
    d.leader([(650, 266), (708, 266), (719, 259)])
    d.lines(740, 264, ["P-256 ECDH", "AES-256-GCM"], 20, 27)
    d.leader([(650, 330), (708, 330), (719, 326)])
    d.lines(740, 332, ["Capped by paid-through", "Maximum 30 days"], 20, 27)

    # Incoming artifact is checked before replacing local installed content.
    arrow(d, 365, 341, 307, 341)
    d.lines(28, 346, ["Verify before install", "Reject stale or older content"], 20, 27)
    d.text(28, 410, "File transfer has a 24-hour window. Initial online activation pins the trusted signing key.", 20, GREY)
    return d.save("offline-transfer")


def runtime_section():
    d = Draft("StayPracticed: shared language runtime and local adapters")
    d.title("RUNTIME SECTION · ONE CONTRACT, LOCAL ADAPTERS")

    # A continuous contract rail is milled into two independently implemented
    # local execution bays. The interface is a data seam, not a network service.
    d.polygon([(39, 79), (1016, 79), (1031, 65), (54, 65)], PALE, width=1.5)
    d.polygon([(1016, 79), (1031, 65), (1031, 134), (1016, 148)], "url(#section-hatch)", width=1.3)
    d.rect(39, 79, 977, 69, PAPER)
    d.text(57, 107, "LanguageRuntime", 22, TEAL, 600)
    d.text(283, 107, "execute · test · format · lint · diagnose", 21, INK, 600)
    d.text(825, 107, "optional trace", 20, GREY)
    d.text(57, 136, "Typed requests and results · explicit language on each native RPC call", 20)

    d.line(152, 149, 152, 180, INK, 1.6)
    d.line(159, 149, 159, 180, GREY, .65)
    d.line(687, 149, 687, 180, INK, 1.6)
    d.line(694, 149, 694, 180, GREY, .65)

    # Browser bay: a cutaway worker enclosure. Meaningful labels occupy its
    # inside face; a lower section names the actual returned contract.
    d.polygon([(39, 322), (400, 322), (457, 287), (96, 287)], "#f1f4ed", width=1.5)
    d.polygon([(39, 322), (400, 322), (400, 336), (39, 336)], "url(#section-hatch)", width=1.3)
    d.polygon([(400, 322), (457, 287), (457, 301), (400, 336)], "#eef0e9", width=1.3)
    d.polygon([(39, 187), (50, 179), (50, 329), (39, 337)], "url(#section-hatch)", width=1.4)
    d.line(39, 187, 431, 187, INK, 1.8)
    d.line(431, 187, 457, 171, GREY, .65)
    d.datum(457, 171, 457, 287)
    d.text(57, 218, "BROWSER", 22, TEAL, 600)
    d.lines(57, 252, ["Local worker and WebAssembly", "Time and output limits"], 20, 30, halo=True)
    d.text(98, 312, "Same-origin browser capabilities", 20, halo=True)
    d.line(39, 344, 431, 344, GREY, .65)
    d.text(57, 371, "Structured results return to the UI", 20)

    # Native bay has a thicker access sleeve. These checks authorize a local
    # runtime request; the approved API is not a general shell/file bridge.
    d.polygon([(546, 187), (576, 169), (576, 325), (546, 343)], "url(#section-hatch)", width=1.6)
    d.polygon([(546, 233), (576, 215), (576, 274), (546, 292)], PAPER, TEAL, width=1.3)
    d.line(546, 187, 1016, 187, INK, 1.5)
    d.line(1016, 187, 1031, 172, GREY, .65)
    d.datum(1031, 172, 1031, 328)
    d.line(546, 343, 1016, 343, INK, 1.8)
    d.line(1016, 343, 1031, 328, INK, 1.2)
    d.text(599, 218, "NATIVE BRIDGE · 127.0.0.1", 22, TEAL, 600)
    d.lines(599, 252, ["Exact origin and bearer capability", "Signed device lease and local approval", "Explicit language runtime operations"], 20, 30)
    d.text(599, 371, "Installed interpreter or compiler", 20)
    d.text(28, 409, "Adapters advertise their capabilities. The native bridge exposes no arbitrary shell or file RPC.", 20, GREY)
    return d.save("runtime-section")


def progress_replay():
    d = Draft("StayPracticed: private local progress and canonical replay")
    d.title("PROGRESS SECTION · LOCAL JOURNAL AND CANONICAL REPLAY")
    d.text(28, 77, "LOCAL PROGRESS", 22, TEAL, 600)
    d.text(744, 77, "OPTIONAL D1 SYNC", 22, TEAL, 600)

    # The local record is opened along its journal/projection seam. The upper
    # workpiece retains private detail; the lower ruled face exposes the atomic
    # evidence, projection and outbox write.
    base = plane(d, (28, 246), 250, 146, 19, fill=PAPER, rows=5, columns=2)
    private = plane(d, (28, 144), 250, 146, 12, fill=PALE, rows=3)
    for i in (0, 1, 2, 3):
        d.datum(*base[i], *private[i])
    label(d, 72, 129, "Source · drafts", INK, 600)
    label(d, 107, 166, "Raw attempt events")
    label(d, 69, 226, "Evidence")
    label(d, 94, 256, "Mastery · reviews")
    label(d, 205, 285, "Outbox")
    d.text(28, 316, "Atomic progress write", 20, TEAL, 600)

    # The narrow wire aperture exposes only two deliberate payload families.
    d.polygon([(409, 104), (427, 93), (427, 286), (409, 297)], "url(#section-hatch)", width=1.6)
    d.rect(408, 155, 20, 76, PAPER, stroke=TEAL, line_width=1.4)
    d.polyline([(319, 279), (390, 279), (390, 191), (408, 191)], TEAL, 1.5, pencil=False)
    d.dot(319, 279)
    arrow(d, 428, 191, 718, 191)
    d.text(460, 139, "Strict wire projection", 21, INK, 600)
    d.lines(460, 171, ["Observation inputs", "Completion summaries"], 20, 50, halo=True)
    d.text(460, 262, "No mastery snapshots", 20, GREY)

    # A canonical ordered ledger is structurally distinct from the private
    # attempt journal. Tick slots are ordering marks, never invented sequence IDs.
    for i, value in enumerate(("Immutable mutation IDs", "Deduplicated retries", "Server-assigned order", "Canonical inputs")):
        y = 122 + i * 43
        x = 744 + i * 7
        d.polygon([(x, y), (1016, y), (1030, y - 9), (x + 14, y - 9)], PAPER, width=1.2)
        d.polygon([(x, y), (1016, y), (1016, y + 31), (x, y + 31)], PAPER, width=1.2)
        d.polygon([(1016, y), (1030, y - 9), (1030, y + 22), (1016, y + 31)], "url(#section-hatch)", width=1.1)
        d.line(x, y + 16, x + 15, y + 16, TEAL, 1.4)
        d.text(x + 26, y + 23, value, 20)

    # Returning canonical inputs merge through replay with still-pending local
    # inputs. Saved mastery post-states never act as mergeable cloud snapshots.
    d.line(875, 283, 875, 340, TEAL, 1.5)
    arrow(d, 875, 340, 192, 340)
    d.line(192, 340, 192, 324, TEAL, 1.5)
    d.text(461, 327, "Pull canonical order", 20, TEAL, 600, halo=True)
    d.text(28, 370, "Replay canonical inputs + pending local inputs", 21, INK, 600)
    d.text(28, 397, "Rebuild local mastery and reviews. Source, drafts and detailed logs never enter the wire format.", 20, GREY)
    return d.save("progress-replay-section")


def coaching_boundary():
    d = Draft("StayPracticed: read-only assistant teaching boundary")
    d.title("MCP SECTION · OPTIONAL COACHING, READ-ONLY TOOLS")
    d.text(28, 78, "EXTERNAL ASSISTANT", 22, TEAL, 600)

    # Open client chamber with two routed, read-only apertures. The assistant is
    # outside local execution and outside the product's learning engine.
    d.line(28, 105, 288, 105, INK, 1.7)
    d.line(28, 105, 28, 247, INK, 1.7)
    d.line(28, 247, 288, 247, INK, 1.7)
    d.polygon([(28, 105), (42, 92), (302, 92), (288, 105)], PALE, width=1.3)
    d.lines(47, 142, ["Read teaching material", "Plan a practice session", "Network connection required"], 20, 32)
    d.line(288, 152, 337, 152, TEAL, 1.5)
    d.line(337, 152, 337, 273, TEAL, 1.5)
    arrow(d, 337, 152, 384, 152)
    arrow(d, 337, 273, 384, 273)

    # A public teaching shelf has no personal data slot or authorization state.
    d.polygon([(404, 107), (1016, 107), (1031, 92), (419, 92)], PALE, width=1.4)
    d.polygon([(404, 107), (419, 92), (419, 187), (404, 202)], "url(#section-hatch)", width=1.4)
    d.line(404, 202, 1016, 202, INK, 1.8)
    d.text(440, 135, "PUBLIC TEACHING", 22, TEAL, 600)
    d.text(440, 167, "Free lessons · guided paths · project starters", 20)
    d.text(1016, 192, "No learner records", 20, GREY, anchor="end")

    # Authorized shelf has an access sleeve and one separately consented
    # progress aperture. It can read scoped records, never grade an attempt.
    d.polygon([(404, 243), (1016, 243), (1031, 228), (419, 228)], PALE, width=1.4)
    d.polygon([(404, 243), (419, 228), (419, 348), (404, 363)], "url(#section-hatch)", width=1.4)
    d.polygon([(1016, 243), (1031, 228), (1031, 348), (1016, 363)], "url(#section-hatch)", width=1.4)
    d.line(404, 363, 1016, 363, INK, 1.8)
    d.text(440, 271, "AUTHORIZED TEACHING", 22, TEAL, 600)
    d.text(440, 303, "Passkey + OAuth PKCE · scoped bearer token", 20)
    d.text(440, 337, "practice:read", 20, INK, 600)
    d.text(640, 337, "progress:read is optional", 20, GREY)

    # A durable assistance mark is the learning consequence of a coached link.
    d.line(47, 274, 47, 339, GREY, .85)
    d.tick(47, 274)
    d.lines(63, 292, ["Coached links preserve", "assisted status; no", "independent mastery credit"], 20, 27)
    d.text(28, 408, "Tools cannot execute code, submit answers, write progress or award mastery.", 20, GREY)
    return d.save("coaching-boundary")


if __name__ == "__main__":
    local_control()
    runtime_section()
    offline_transfer()
    progress_replay()
    coaching_boundary()
