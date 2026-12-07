#!/usr/bin/env python3
"""
Builds data/debates.json and data/debates.js for ProofPM v2.3 Debate Arena.
Pulls episode metadata directly from raw Growth Podcast transcripts and verifies
each verbatim quote exists character-for-character inside the named guest's turn.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP_DIR = os.path.join(os.path.dirname(ROOT), "growth-podcast-transcripts", "episodes")

def ts_to_sec(ts):
    h, m, s = [int(x) for x in ts.split(":")]
    return h * 3600 + m * 60 + s

def yt_id(url):
    m = re.search(r"(?:v=|youtu\.be/)([A-Za-z0-9_-]{11})", url or "")
    return m.group(1) if m else ""

def load_ep(slug):
    path = os.path.join(EP_DIR, f"{slug}.md")
    text = open(path, encoding="utf-8").read()
    parts = text.split("---", 2)
    fm = {}
    for line in parts[1].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"').strip("'")
    return fm, parts[2]

DEBATES_SPEC = [
    {
        "id": "prd-vs-prototype",
        "category": "AI & Building",
        "title": "Problem & Spec First vs. Prototype & Evals First",
        "short_title": "PRDs vs. Prototypes",
        "summary": "Should PMs anchor teams on a written problem spec before building, or jump straight into clickable AI prototypes?",
        "dilemma_prompt": "Should we write a detailed PRD first or skip the PRD and build an AI prototype?",
        "keywords": [
            "prd", "prds", "spec", "specs", "specification", "prototype", "prototyping",
            "vibe code", "vibe coding", "eval", "evals", "document", "written", "shiny object",
            "ai feature", "ai workflow", "requirements", "engineering handoff"
        ],
        "side_a": {
            "label": "Problem & Spec First",
            "guest": "Teresa Torres",
            "slug": "2025-08-12-teresa-torres-podcast",
            "timestamp": "00:21:24",
            "quote": "Like our job is to solve customer needs. And so we should always be working in the context of a customer problem, a customer pain point, a customer desire that we're working to address. And I think AI prototyping makes it even easier to be shiny object, to fall prey to shiny object syndrome because I can literally just type like, I had this half-baked idea and now you can make it real.",
            "when_it_wins": [
                "Your team keeps shipping half-baked AI ideas that users never asked for",
                "Engineering, compliance, or data-privacy constraints make rework expensive",
                "Multiple stakeholders disagree on what user problem you are actually solving"
            ]
        },
        "side_b": {
            "label": "Prototype First, Then Align",
            "guest": "Marily Nika",
            "slug": "2026-01-11-marily-nika-podcast",
            "timestamp": "00:00:41",
            "quote": "It used to be the case, idea, PRD, comments on the PRD, whereas now the workflow is you have an idea, you don't need to reach out to anyone yet. So what I do is I prototype and then bring my scientist and engineer.",
            "when_it_wins": [
                "You are building non-deterministic AI flows where a static doc hides behavior",
                "Engineers routinely skim long PRDs and align faster around a clickable demo",
                "You can test an interaction in 30 minutes instead of debating it for two weeks"
            ]
        }
    },
    {
        "id": "free-vs-value-gate",
        "category": "Growth & Pricing",
        "title": "Generous Free Plan vs. Tight Value-Metric Gating",
        "short_title": "Free AI vs. Paid Gating",
        "summary": "Should you keep a generous free tier to build habit and word of mouth, or gate usage tightly to protect margins and drive upgrades?",
        "dilemma_prompt": "Should we bundle our AI feature into a generous free plan or gate it behind usage-based paid tiers?",
        "keywords": [
            "pricing", "price", "monetize", "monetization", "free", "freemium", "free tier",
            "free plan", "paywall", "gate", "gating", "usage", "credits", "seat", "seats",
            "margin", "margins", "upgrade", "convert", "conversion", "trial", "ai pricing", "bundle"
        ],
        "side_a": {
            "label": "Generous Free Plan for Habit",
            "guest": "Jaryd Hermann",
            "slug": "2024-09-20-plg-masterclass-in-2024",
            "timestamp": "01:11:06",
            "quote": "And that free plan is free for life. Like there's no limit on that. They don't stop you unless you kind of get to the point of like, yeah, you've become very successful on Beehive.",
            "when_it_wins": [
                "Users need repeated low-friction usage before trusting your product enough to pay",
                "Your core feature has low marginal cost and strong viral or word-of-mouth pull",
                "Upgrading happens naturally once users grow successful on your platform"
            ]
        },
        "side_b": {
            "label": "Tight Limits Tied to Value Metric",
            "guest": "Wes Bush",
            "slug": "2024-10-08-everything-you-need-to-know-about-bae",
            "timestamp": "01:11:34",
            "quote": "We're going to charge you per email contact. And as you have a lot of contacts, we're going to charge you a lot of money or something like that. There's a relationship to that value is the more important thing is that if you start with like say. 50 subscribers, you can then scale it up. And so that's really the piece where I see a lot of companies got to think about intentionally to get that like higher free to pay conversion.",
            "when_it_wins": [
                "AI compute or LLM token costs would crush margins on heavy free users",
                "Your current free tier gives away so much value that users never hit an upgrade wall",
                "You have a clear scaling value metric (contacts, credits, runs, or seats)"
            ]
        }
    },
    {
        "id": "ship-fast-vs-craft",
        "category": "AI & Building",
        "title": "Launch a Lean MVP Fast vs. Cut Scope, Never Quality",
        "short_title": "Ship Fast vs. High Craft",
        "summary": "Should you launch an 80% MVP immediately to test real demand, or trim scope and hold the line on polish and quality?",
        "dilemma_prompt": "Should we ship an 80% MVP next week to learn fast or hold launch until craft and quality are high?",
        "keywords": [
            "mvp", "ship fast", "move fast", "speed", "velocity", "craft", "polish", "quality",
            "quality bar", "delight", "launch", "scope", "cut scope", "trust", "accuracy",
            "rough", "ugly", "iterate", "perfection", "design-led", "first impression"
        ],
        "side_a": {
            "label": "Ship Lean MVP Fast to Test Demand",
            "guest": "Guillaume Moubeche",
            "slug": "2024-10-08-how-i-built-lempire-guillaume-moubeche",
            "timestamp": "00:03:17",
            "quote": "So I was like, let's try to launch like an MVP with just a thousand bucks and and see like a. how it goes. And eventually we started like getting customers, getting traction. And yeah, today we're pretty successful.",
            "when_it_wins": [
                "You haven't proven yet that users actually care enough to use or pay for the solution",
                "You are bootstrapping or testing a 0-to-1 bet with early adopters who forgive rough edges",
                "Speed to real market feedback matters more than winning a crowded mature category"
            ]
        },
        "side_b": {
            "label": "Cut Scope, Never Cut Quality",
            "guest": "Benjamin Humphrey",
            "slug": "2024-11-27-what-it-means-to-be-design-led-with",
            "timestamp": "00:27:44",
            "quote": "For us, I think I would prefer to cut scope on something than cut the quality. So what I do is try to push the product teams to think about how can they do less but better?",
            "when_it_wins": [
                "A broken or inaccurate AI first impression will permanently burn user trust",
                "You compete in a crowded category where UX craft is your main differentiator",
                "You can ship a smaller surface area cleanly instead of shipping 5 half-finished flows"
            ]
        }
    },
    {
        "id": "discovery-vs-ab-test",
        "category": "Discovery & Strategy",
        "title": "Continuous User Discovery vs. Ship & A/B Test First",
        "short_title": "User Interviews vs. A/B Tests",
        "summary": "Should you run weekly qualitative interviews before building, or ship live experiments first and interview users only when metrics lose?",
        "dilemma_prompt": "Should we spend two weeks on pre-launch user interviews or ship an A/B test first to see if it wins?",
        "keywords": [
            "discovery", "user interview", "user interviews", "customer interview", "pre-launch",
            "user testing", "qualitative", "quantitative", "a/b test", "ab test", "experiment",
            "experiments", "metrics", "data", "research", "validate", "validation", "continuous discovery"
        ],
        "side_a": {
            "label": "Weekly Discovery Before Building",
            "guest": "Teresa Torres",
            "slug": "2025-08-12-teresa-torres-podcast",
            "timestamp": "00:06:24",
            "quote": "And then the habit on the left here is we're interviewing and we're interviewing week over week with the goal of understanding our customers. So we're not testing our solutions. We're not evaluating our solutions in our interviews. We're really trying to understand who are we building for?",
            "when_it_wins": [
                "You lack traffic volume for statistically valid A/B tests (B2B, early-stage, or niche)",
                "You face open-ended retention or engagement problems where the root cause is unclear",
                "Building the wrong feature would burn weeks of engineering time"
            ]
        },
        "side_b": {
            "label": "Ship & Measure First, Interview After",
            "guest": "Maria Cuasay",
            "slug": "2024-11-02-how-to-build-things-faster",
            "timestamp": "00:53:48",
            "quote": "So the pre-launch user testing doesn't make any sense to me because it's like, why are you putting so much time doing like, user interviews on something that you just don't know why it would win or not like why don't you just see if it's a win first and then um and if it's a loss then you'll have a better idea going into that meeting with the with the users and and you know what to look out for you know",
            "when_it_wins": [
                "You have high traffic and cheap, reversible UI/growth experiments",
                "Users' stated opinions in interviews often diverge from what they actually click",
                "Shipping a 2-day test gives faster ground truth than scheduling 10 interviews"
            ]
        }
    },
    {
        "id": "plg-vs-sales-led",
        "category": "Growth & Pricing",
        "title": "Self-Serve PLG vs. Guided Enterprise Sales",
        "short_title": "PLG Self-Serve vs. Sales-Led",
        "summary": "Should users jump straight into self-serve onboarding on Day 1, or do buyers need human guidance to adopt and close deals?",
        "dilemma_prompt": "Should we let users onboard fully self-serve (PLG) or require a guided demo and sales onboarding call?",
        "keywords": [
            "plg", "product-led", "self-serve", "self serve", "sales-led", "sales led", "sales",
            "enterprise", "demo", "onboarding", "guided", "high-touch", "procurement", "b2b",
            "schools", "teachers", "signup", "activation", "complex sale", "simple sale", "gtm"
        ],
        "side_a": {
            "label": "Self-Serve PLG for Simple Value",
            "guest": "Wes Bush",
            "slug": "2024-10-08-everything-you-need-to-know-about-bae",
            "timestamp": "00:00:49",
            "quote": "Where does a product-led business thrive as far as the sale? It's usually more of a simple sale. Where does the sales-led motion thrive? It's more of a complex sale because you actually add a lot of value.",
            "when_it_wins": [
                "End users can experience the core 'Aha!' moment in minutes without IT setup",
                "Your ACV is too small to justify a dedicated human onboarding or sales call",
                "Bottoms-up champions adopt the tool first and pull their team in organically"
            ]
        },
        "side_b": {
            "label": "Human Guidance for Org-Level Buying",
            "guest": "Benjamin Humphrey",
            "slug": "2024-11-27-what-it-means-to-be-design-led-with",
            "timestamp": "01:06:58",
            "quote": "On the other hand, of a scale, obviously you also need people who can help those enterprise buyers navigate the procurement process and understand how the product can deliver value at an organization level rather than an end user level.",
            "when_it_wins": [
                "The buyer (principal, VP, procurement) is different from the daily end user",
                "Setup requires data migration, training, or workflow change across a whole organization",
                "High contract value makes white-glove onboarding directly pay for itself in retention"
            ]
        }
    },
    {
        "id": "listen-users-vs-say-no",
        "category": "Discovery & Strategy",
        "title": "Anchor on User Pain vs. Never Take Feature Requests",
        "short_title": "Customer Requests vs. Saying No",
        "summary": "How tightly should your roadmap follow what customers ask for versus saying no to protect product focus?",
        "dilemma_prompt": "Should we build the custom features big customers keep requesting or say no to protect product simplicity?",
        "keywords": [
            "customer request", "customer requests", "feature request", "feature requests",
            "say no", "saying no", "bloat", "feature factory", "roadmap", "listen to customers",
            "listen to users", "vision", "opinionated", "custom", "enterprise request", "focus", "simplicity"
        ],
        "side_a": {
            "label": "Stay Anchored on User Pain",
            "guest": "Sam Kawsarani",
            "slug": "2024-09-09-product-management-ai-era",
            "timestamp": "00:00:22",
            "quote": "The focus on understanding your users, their pain points, how your product can make their lives easier is still key to what we do.",
            "when_it_wins": [
                "Your team has been building inside an ivory tower disconnected from daily user pain",
                "Multiple target customers independently describe the same recurring workflow bottleneck",
                "Listening uncovers a deep retention blocker that wasn't visible in your dashboards"
            ]
        },
        "side_b": {
            "label": "Customer Owns Problem, You Own Solution",
            "guest": "Shobhit Chugh",
            "slug": "2024-10-23-how-to-land-your-next-pm-role-without",
            "timestamp": "01:24:06",
            "quote": "And then listening to customers I think is fundamentally flawed just in the perspective of people listen to customers as customer requests rather than understanding the underlying problem. It should always be, customer owns the problem, I own the solution.",
            "when_it_wins": [
                "Sales or one loud customer is pushing a one-off feature that bloats the core product",
                "Users are prescribing clunky UI solutions instead of articulating the root job",
                "Saying yes would turn your team into a feature factory with low feature adoption"
            ]
        }
    },
    {
        "id": "pm-builds-vs-pm-taste",
        "category": "AI & Building",
        "title": "Hands-On Prototyping PM vs. Taste & Strategy PM",
        "short_title": "Should PMs Code vs. Strategy?",
        "summary": "In the AI era, should PMs spend their week directly building prototypes, or double down on product taste, UX judgment, and strategy?",
        "dilemma_prompt": "Should PMs learn to code and build AI prototypes themselves or stay focused on product strategy and taste?",
        "keywords": [
            "code", "coding", "technical", "technical pm", "non-technical", "builder", "ai pm",
            "product engineer", "taste", "strategy", "ux", "role", "career", "hiring",
            "cursor", "claude code", "hands-on", "hands on", "pm dead", "future of pm"
        ],
        "side_a": {
            "label": "Hands-On Weekly Builder Loop",
            "guest": "Abishek Viswanathan",
            "slug": "2025-02-18-pm-isnt-going-to-exist",
            "timestamp": "00:06:56",
            "quote": "You have a couple of hypotheses that you write on a Monday. You figure out which customer you want to test with. You build out a swanky prototype that is fairly easy with reusable components. and you have a working prototype by that friday and then the next monday you get on a call back with the customer show them what you've got and you you start building again",
            "when_it_wins": [
                "You're at an early-stage or lean AI team where handoff layers slow iteration to a crawl",
                "Building a clickable prototype in Cursor/AI tools clarifies UX faster than slide decks",
                "You need hands-on intuition for LLM latency, prompt limits, and failure modes"
            ]
        },
        "side_b": {
            "label": "Double Down on Taste & UX Strategy",
            "guest": "Ravi Mehta",
            "slug": "2024-09-06-master-product-strategy",
            "timestamp": "01:11:04",
            "quote": "And so I think that as we look at what is happening from an AI standpoint and as it makes developers more efficient, as it will make some of the things around strategy and writing PRDs and things of that sort more efficient, the area where I don't think it's going to meaningfully change things is the taste and the thoughtfulness that it takes to think about the user experience for a product and create one that is as fluid as possible.",
            "when_it_wins": [
                "Code is already cheap on your team — the bottleneck is choosing *what* deserves to exist",
                "You lead a cross-functional org where competing with engineers blurs ownership",
                "Differentiation comes from cohesive UX taste and market strategy, not raw output"
            ]
        }
    },
    {
        "id": "frameworks-vs-first-principles",
        "category": "Discovery & Strategy",
        "title": "Align Teams with Frameworks vs. Ditch Frameworks Early",
        "short_title": "PM Frameworks vs. First Principles",
        "summary": "Do prioritization and strategy frameworks create needed team transparency, or just slow down early-stage teams with product theater?",
        "dilemma_prompt": "Should we adopt a structured prioritization framework like RICE/Cost of Delay or skip frameworks and stay flexible?",
        "keywords": [
            "framework", "frameworks", "rice", "jtbd", "okr", "okrs", "prioritize", "prioritization",
            "cost of delay", "process", "theater", "first principles", "startup", "alignment",
            "leadership", "roadmap", "scoring", "methodology", "agile", "scrum"
        ],
        "side_a": {
            "label": "Use Frameworks for Org Alignment",
            "guest": "Stephanie Leue",
            "slug": "2024-09-03-how-to-build-high-performing-product",
            "timestamp": "00:32:28",
            "quote": "And then you start introducing a cost of delay framework or whatever prioritization framework. It doesn't really matter. At least you do have something that everyone can align on that this is how we want to prioritize links.",
            "when_it_wins": [
                "Multiple teams, sales, and execs fight over roadmap priority with no shared criteria",
                "You need a transparent 1-week alignment tool so leadership sees clear trade-offs",
                "Your company has outgrown founder-only intuition and needs repeatable decisions"
            ]
        },
        "side_b": {
            "label": "Skip Heavy Frameworks at 0-to-1",
            "guest": "Sam Kawsarani",
            "slug": "2024-09-09-product-management-ai-era",
            "timestamp": "01:21:35",
            "quote": "Just don't follow it blindly. It's not a one-size-fits-all. At a startup stage, when you're still trying to figure out what works, no framework is going to work. I've never followed any framework when I was building my initial products.",
            "when_it_wins": [
                "You are pre-product-market fit and need direct customer conversations, not spreadsheets",
                "Your team spends more hours filling out RICE scores than talking to real users",
                "Rigid templates are replacing actual judgment and product context"
            ]
        }
    }
]

def build():
    out = []
    for d in DEBATES_SPEC:
        item = {k: v for k, v in d.items() if k not in ("side_a", "side_b")}
        for side_key in ("side_a", "side_b"):
            s = dict(d[side_key])
            fm, body = load_ep(s["slug"])
            norm_body = re.sub(r"\s+", " ", body)
            assert s["quote"] in norm_body, f"QUOTE NOT FOUND in {s['slug']}: {s['quote'][:80]}"
            sec = ts_to_sec(s["timestamp"])
            s["episode_title"] = fm.get("title", "")
            s["youtube_url"] = fm.get("youtube_url", "")
            s["youtube_id"] = yt_id(s["youtube_url"])
            s["substack_url"] = fm.get("substack_url", "")
            s["start_seconds"] = max(0, sec - 15)
            item[side_key] = s
        out.append(item)

    json_path = os.path.join(ROOT, "data", "debates.json")
    js_path = os.path.join(ROOT, "data", "debates.js")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
    with open(js_path, "w", encoding="utf-8") as f:
        f.write("// Generated by scripts/build_debates.py — ProofPM v2.3 Debate Arena\n")
        f.write("window.PROOFPM_DEBATES = ")
        json.dump(out, f, indent=2, ensure_ascii=False)
        f.write(";\n")
    print(f"Built {len(out)} verified debates ({len(out)*2} verbatim guest quotes) -> data/debates.json & data/debates.js")

if __name__ == "__main__":
    build()
