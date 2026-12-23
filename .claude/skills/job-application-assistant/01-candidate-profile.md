---
framework_version: 1.2.0
---

# Candidate Profile

<!-- Master Resume and Single Source of Truth for Ishan Rastogi -->

## Permanent Guardrails for Applications

### 1. Truthfulness & Zero Fabrication (Global Rule)
- **Source of Truth:** Every claim, metric, project title, and technical skill must come strictly from this master profile. Reorder, trim, and emphasize existing bullets to match a job description, but NEVER invent new metrics, unverified percentage gains, academic ranks (e.g. no "Rank 1"), or unverified claims.
- **No Unmeasured Numbers:** Only use exact metrics present in this profile (e.g., 9.42/10 CGPA, 98.84 percentile, 0% job-collision rate, 60-second JWT expiry, 1-2GB tmpfs cap, 4-hour session limit, 960-minute free-tier cap, 20 req/min rate limit, 5 msgs/min rate limit). Never invent unmeasured percentage improvements or performance gains.
- **No Defenseless Practices or Buzzwords:** Never claim "open-source" without an explicit public repository link. Do not add CI/CD, GitHub Actions, TDD, unit testing, or buzzwords like "high-throughput" or "production-grade" unless explicitly documented in this profile.
- **Role & Scope Fidelity:** Maintain exact project names and role scopes. Do not upgrade collaborative or 2-person team roles into solo management or director claims.

### 2. Candidate Stage & Skills Filtering
- **Fresher / Student Transparency:** Always state clearly that Ishan is an undergraduate B.Tech CSE student at IIIT Bhopal (2024–Present, Expected Graduation: August 2028) targeting internships, part-time, or student-eligible engineering roles.
- **20-Minute Quiz Rule for Skills:** Only list technical skills that are directly backed by a project or experience entry on the CV. Omit any tools, libraries, or languages that have no project evidence.

### 3. Content Quality & Structure
- **Summary:** Maximum 1–2 concise lines without generic fluff.
- **Bullet Density:** 2–4 strongest, outcome-led bullets per project/experience. Drop weaker bullets to save vertical space.
- **Zero Repetition:** Do not repeat the same sentences across summary, skills, project bullets, and cover letter.

### 4. Cover Letter Standards
- **Format:** Strictly 1 page, written in 3–4 short, natural prose paragraphs. NEVER use bullet points in a cover letter.
- **Tone & Content:** Eliminate generic filler ("strong enthusiasm", "passionate about", "gold standard"). Reference 1–2 specific projects in narrative form, connect them to the company's product/mission, and plainly state availability and student timeline.

### 5. Layout, LaTeX & Formatting Guardrails
- **Strict 1-Page Limit (Fresher/Intern Standard):** Every compiled CV and every Cover Letter MUST fit strictly on 1 single page (A4 size). Automatically adjust spacing or trim secondary bullets if a CV ever spills onto page 2.
- **LaTeX Hygiene:** Never wrap numbers, fractions, or units (like `9.42/10` or `5 req/min`) in LaTeX math mode (`$...$`) or tildes (`~`). Render single-year projects as `2025` (never `2025-2025`). Use clean ASCII hyphens for date ranges.
- **Visual Consistency:** Single clean font, 10–10.5pt body text, plain standard bullets (no emojis or decorative icons), left-aligned text, single-line contact header (`Bhopal, Madhya Pradesh, India` with working clickable links for GitHub, LinkedIn, and live demos), and ensure headings never sit orphaned at the bottom of a page.

---

## Identity
- **Name:** Ishan Rastogi
- **Location:** Bhopal, Madhya Pradesh, India
- **Phone:** +91-9451116684
- **Email:** ishanrastogi987654321@gmail.com
- **LinkedIn:** https://linkedin.com/in/ishan-rastogi-303550225
- **GitHub:** https://github.com/ishanrastogi98
- **Status:** Undergraduate Student (B.Tech CSE, IIIT Bhopal, Class of 2028) & Tech Coordinator at INSPIRE
- **Constraints:** Highly prefers Remote (India & International). Open to on-site/hybrid internships in major Indian tech hubs (Bengaluru, Hyderabad, Pune, Gurugram/Noida). Targeting Summer 2027 internships, 6-month internships, and remote part-time/contract SWE roles.

### Languages
| Language | Level | Notes |
|----------|-------|-------|
| English | Professional working proficiency / Fluent | Primary working language for codebase, documentation, and communication |
| Hindi | Native | Native fluency |

---

## Education

| Degree | Period | Institution | Details |
|--------|--------|-------------|---------|
| B.Tech in Computer Science and Engineering | 2024 - Present (Expected August 2028) | Indian Institute of Information Technology, Bhopal | Current CGPA: 9.42 / 10. Core Topics: Data Structures & Algorithms, Object-Oriented Programming, Database Management Systems, Operating Systems, Computer Networks. JEE Mains 2024: 98.84 Percentile. |

---

## Professional Experience

### Tech Coordinator — INSPIRE, IIIT Bhopal (2024 - Present)
*Bhopal, India (Official Technical Club of IIIT Bhopal)*
- Co-developed and maintained the club official web platform as part of a 2-person core engineering team, using Next.js 16 and React 19.
- Coordinated technical workflows including authentication, database integration, and deployment processes.
- Collaborated with core team members to support scalable systems for events, quizzes, and registrations.

### Virtual Intern, Ethical Hacking & Penetration Testing — C-DAC Noida (Cyber Gyan Project) (16 Jun 2025 - 31 Jul 2025)
*Online Training Program & Virtual Internship | Centre for Development of Advanced Computing (C-DAC), Noida (A Scientific Society of MeitY, Govt. of India) | 46 days (~6.5 weeks) | Cert. No.: 1650/337184/CG/(27)/2025*
- Completed a 6-week C-DAC (Govt. of India, MeitY) Virtual Internship and Training Program in Ethical Hacking and Penetration Testing under the Cyber Gyan Project (16 Jun - 31 Jul 2025).
- Analyzed 9-10 network packets in Wireshark, inspecting payload data and hex dumps to distinguish plaintext from encrypted information and understand protocol structure.
- Performed network scanning and reconnaissance with Nmap on 4-5 lab machines, covering host discovery, port scanning, and service identification to map open ports and attack surface.
- Completed guided training on Google Advanced Search Operators (Google Dorking) to build OSINT and passive information-gathering fundamentals (guided tutorials only; no live target searches).
- Gained foundational exposure to packet inspection, reconnaissance, and OSINT workflows used in ethical hacking and vulnerability assessment.
- **Strict Scope Guardrails (Do NOT claim):** Do NOT claim exploitation, Metasploit, Burp Suite, decryption, Google Dorking on live targets, specific Nmap flags (`-sV`, `-O`, NSE), or real-world client engagements. Level is foundational ("hands-on exposure" and "fundamentals").

---

## Independent Projects

### GPUCloud — Distributed GPU/CPU Compute Platform (Jun 2026 - Dec 2026)
*Canonical Source & STARL Kit:* [`documents/projects/gpucloud_master_pack.md`](../../../documents/projects/gpucloud_master_pack.md)  
*Control Plane (Live):* https://gpu-cloud-pi.vercel.app/  
*Desktop App Release (.msi):* https://github.com/IshanRastogi98/GPUCloudHost-Releases/releases  
*Tech Stack:* Next.js 16, React 19, TypeScript, Node.js, Express, Dockerode, Docker, WSL2, PostgreSQL (Neon), Drizzle ORM, NextAuth v5, Upstash Redis, Supabase Storage, Razorpay, Cloudflare Tunnel, Tauri v2 (Rust, WiX v3.14.1), Vercel, Vitest, Jest.
- Evolved a single-machine Python/FastAPI + SQLite prototype into a three-component platform: a Next.js 16 / React 19 control plane deployed on Vercel (48 API routes, 10 PostgreSQL tables, 13 Drizzle migrations), a TypeScript/Express/Dockerode host daemon on Windows via WSL2, and a Tauri v2 (Rust) desktop installer (3.84 MiB `.msi` with published SHA-256).
- Removed all database credentials from the host runtime and routed every host operation through authenticated control-plane APIs, using short-lived HS256 JWTs with issuer/audience binding, action/path scoping, `kid` key rotation, and `jti` replay protection stored in PostgreSQL.
- Built a leased batch-job lifecycle (`FOR UPDATE SKIP LOCKED` claims, expiring lease tokens bound to host ID, fenced progress and completion, cancel/drain handling, stale-lease reapers) running FFmpeg video encoding and Blender frame rendering in digest-pinned Docker runners.
- Implemented a container sandbox policy: non-root users, all Linux capabilities dropped (`CapDrop: ["ALL"]`), `no-new-privileges`, read-only root filesystem, cgroup v2 limits (4 GiB RAM, no swap, 256 PIDs, 2 vCPUs), network-disabled batch runners, an ICC-disabled tenant bridge, `DOCKER-USER` egress rules, and loopback-bound ports (`127.0.0.1:4001` operator console), enforced by a HostConfig validator and sandbox tests.
- Made billing and storage server-authoritative: charges derived from server-side timestamps in single-roundtrip PostgreSQL CTEs (Neon HTTP driver), a Razorpay INR/paise wallet with HMAC-SHA256 idempotent webhooks and debt-first settlement, and presigned uploads with tenant-scoped keys and atomic quota accounting.
- Authored and ran 72 automated tests across 13 suites (44 Vitest, 28 Jest) covering JWT auth, billing, quotas, OTP/OAuth, Redis, job leases and fencing, storage reaping, sandbox policy, GPU locking, host lifecycle, and drain, all passing in local runs (Dec 2026).
- Validated the 3.84 MiB Windows `.msi` installer on a fresh Windows 11 Azure VM (CPU-only): with WSL/virtualization features, Ubuntu, and Docker Desktop in place, the app provisioned Node.js 22, served Jupyter through a Cloudflare tunnel, completed a video-encoding job, and exited cleanly via Safe Drain.
- Ran a three-layer live security audit (Windows, WSL2, in-container) and shipped hardened security headers on Vercel (HSTS with preload, CSP, `X-Frame-Options: DENY`, `frame-ancestors 'none'`, Permissions-Policy).
- **Honest Boundaries & Guardrails (§7.1):** Single-host assumptions remain (`host id = 1`, in-process GPU locks); WSL/virtualization features, Ubuntu, and Docker Desktop are manual prerequisites; GPU passthrough, Doctor output, and reboot persistence were not tested on the fresh VM. Never claim CI/CD, Kubernetes, AWS/GCP, Terraform, ML training/inference, "high availability", user counts, revenue, throughput, latency, or third-party audits.

### INSPIRE — IIIT Bhopal Club Official Website (2025)
*Live:* https://inspire-bhopal.vercel.app  
*Tech Stack:* Next.js 16, React 19, Firebase Auth, Firebase Admin SDK, Firestore, Tailwind CSS, Material UI (MUI), Zod, React Hook Form, Framer Motion, Cloudinary.
- Developed the official website for IIIT Bhopal's technical club using Next.js 16 and React 19, implementing dynamic metadata, server-side rendering (SSR), and dynamic routing for SEO.
- Built authentication, session management, and role-based access control (RBAC) using Firebase Auth and Firebase Admin SDK.
- Designed automated quiz workflows with time-bound server-side evaluation and validated submissions, integrating Firestore and Cloudinary for media and resource management.

### MindsViewMsg — Anonymous Messaging Platform (2025)
*Live:* https://mindsviewmsg.vercel.app  
*Tech Stack:* Next.js 16, React 19, TypeScript, NextAuth.js, MongoDB, Mongoose, Zod, Tailwind CSS, Radix UI, Framer Motion, bcrypt, LRU Cache.
- Built a privacy-first anonymous messaging application using Next.js 16, TypeScript, NextAuth.js, and bcrypt credential hashing.
- Designed strict server-side validation using Zod to block malformed payloads and prevent injection abuse.
- Implemented per-route LRU-based rate limiting across 5 endpoint tiers (e.g., 5 messages/min, 5 verification attempts per 10 min, 3 code resends per 15 min) to throttle abuse and mitigate spam requests.

---

## Technical Skills (Filtered by 20-Minute Quiz Rule)

### Languages & Runtimes
- TypeScript, JavaScript (Node.js, ES6+), Python, Rust, SQL, Bash, PowerShell, C, C++

### Frontend Engineering
- React 19, Next.js 16 (App Router), Tailwind CSS 4, Radix UI, shadcn/ui, Material UI, HTML5, CSS3, Zod

### Backend & Systems
- Express.js, Next.js API Routes, RESTful APIs, WebSockets, NextAuth v5 (credentials, Google, GitHub OAuth), JWT (HS256, `kid` rotation, `jti` replay protection), HMAC-SHA256, Pino Logging, Vercel Cron

### Databases & Cloud Storage
- PostgreSQL (Neon serverless), Drizzle ORM, SQL migrations, CTEs, Row-Level Locking (`FOR UPDATE SKIP LOCKED`), SQLite, Upstash Redis (`MULTI/EXEC`), Supabase Storage (presigned URLs), MongoDB, Mongoose, Firebase Firestore

### Containers, Infrastructure & Desktop
- Docker, Dockerode, WSL2, cgroups v2, iptables (`DOCKER-USER`), Cloudflare Tunnel (`cloudflared`), NVIDIA GPU / `nvidia-smi`, FFmpeg, Blender, Tauri v2 (Rust, WebView2), WiX Toolset (MSI packaging), Vercel, Azure (VM used for installer testing)

### Payments, Auth & Testing
- Razorpay Checkout & HMAC-SHA256 Webhooks (INR/paise ledger), NextAuth.js v5, Firebase Auth / Admin SDK, bcrypt, Vitest, Jest

### Engineering Tools & AI Workflows
- Git, GitHub, Claude Code, Vercel, Postman, Zod

### AI & Machine Learning (Foundational / Applied)
- **LLM & Agentic Tooling:** LangGraph, LangChain (Basics), Prompt Engineering, AI SDKs (Google AI SDK, Vercel AI SDK)
- **Machine Learning (Beginner):** scikit-learn, ML Fundamentals (beginner level; do NOT claim production ML model deployment or unverified metrics)

### Cybersecurity (Ordered by Strength)
- **Tools:** Wireshark, Nmap
- **Techniques:** Packet Analysis, Hex/Payload Inspection, Network Scanning, Port Scanning, Reconnaissance, Footprinting, OSINT Fundamentals
- **Domains:** Ethical Hacking, Penetration Testing (Fundamentals), Network Security, Vulnerability Assessment (Basics), Information Gathering, Google Advanced Search Operators (OSINT fundamentals)

---

## Certifications
- Ethical Hacking and Penetration Testing and Virtual Internship, C-DAC Noida (Cyber Gyan Project, MeitY, Govt. of India) | Jun-Jul 2025 | Cert. No. 1650/337184/CG/(27)/2025

---

## Cybersecurity Tailoring Rules (C-DAC)
- **Security / SOC / VAPT roles:** Lead with the C-DAC Virtual Intern entry and use all 4-5 verified bullets.
- **Software / Data / AI roles:** Keep one bullet plus the Cybersecurity skills line to show security awareness.
- **Keyword mirroring:** Mirror the job description's exact terms where truthful (e.g., "packet analysis" vs. "traffic analysis", "VAPT" vs. "penetration testing").
- **Indian PSU, government, and large-enterprise roles:** Highlight the C-DAC / MeitY credibility in the summary line.

---

## Honors and Awards
- **Joint Entrance Examination (JEE) Mains 2024**: 98.84 Percentile (National level engineering entrance examination in India among 1.4 million candidates).

---

## References
- References available upon request.
