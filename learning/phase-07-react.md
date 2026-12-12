# Phase 7 — React Frontend

> Reminder: the auth lessons (23–28) are the client-side mirror of Phase 5.
> Phase 5 built password hashing, JWT, and roles on the backend; here we
> consume them. Reuse the same restaurant roles so the UI maps onto the API.

## Learning Objectives

- Build a React app with Vite: components, JSX, props, state
- Learn **every core hook through hands-on experiments**: `useState`,
  `useEffect`, `useRef`, `useMemo`, `useCallback`, `useContext`,
  `useReducer`, and custom hooks — predict → run → break → explain
- Use Browser DevTools confidently: Elements, Console, Sources, Network
  (especially the **Headers** section), and the Application tab
- Explain HTTP headers, sessions vs tokens, and how JWT login works
  end-to-end between React and FastAPI
- Implement role-based UI: protected routes, conditional rendering by role
- Manage server state with TanStack Query and client state with Zustand
- Persist data in the browser: localStorage vs IndexedDB, offline basics
- Structure a senior-level frontend: feature folders, layering,
  error boundaries, performance, security

## Lesson Sequence

### Part A — React Foundations

| # | Lesson | Status |
|---|--------|--------|
| 1 | Toolchain: Node, npm, Vite dev server, project tour | ⬜ |
| 2 | Components & JSX — HTML that lives inside JavaScript | ⬜ |
| 3 | Props, children & composition | ⬜ |
| 4 | Rendering lists, `key` prop & conditional UI | ⬜ |
| 5 | Forms & controlled inputs | ⬜ |

### Part B — Hooks Lab (each hook = one experiment)

| # | Lesson | Status |
|---|--------|--------|
| 6 | `useState` — experiment: batching, stale state, functional updates | ⬜ |
| 7 | `useEffect` — experiment: deps array, mount/unmount, cleanup, infinite loop *on purpose* | ⬜ |
| 8 | `useRef` — experiment: DOM access vs state; values that don't re-render | ⬜ |
| 9 | `useMemo` & `useCallback` — experiment: count renders before/after, when NOT to memoize | ⬜ |
| 10 | `useContext` — experiment: feel the prop-drilling pain, then fix it | ⬜ |
| 11 | `useReducer` — experiment: rebuild `useState`, model the order cart | ⬜ |
| 12 | Custom hooks — experiment: build `useToggle` and `useLocalStorage` | ⬜ |

### Part C — Browser DevTools & HTTP Headers

| # | Lesson | Status |
|---|--------|--------|
| 13 | DevTools basics: Elements, Console, Sources, breakpoints | ⬜ |
| 14 | Network tab: request list, waterfall, timing, status codes | ⬜ |
| 15 | The **Headers** section: request vs response headers, `Content-Type`, `Accept` | ⬜ |
| 16 | `Authorization`, cookies & custom headers — read real traffic from our own API | ⬜ |
| 17 | CORS errors in the Network tab — what they actually mean and who fixes them | ⬜ |
| 18 | Application tab: cookies, local/session storage, IndexedDB viewer | ⬜ |

### Part D — Talking to the Backend

| # | Lesson | Status |
|---|--------|--------|
| 19 | `fetch` → Axios: instances, `baseURL`, first API call | ⬜ |
| 20 | Loading, error & empty states — never leave a blank screen | ⬜ |
| 21 | React Router: pages, URL params, navigation | ⬜ |
| 22 | CRUD screens against the real API (menu items) | ⬜ |

### Part E — Auth: Sessions, Tokens, JWT & Roles

| # | Lesson | Status |
|---|--------|--------|
| 23 | Sessions vs tokens — cookies vs the `Authorization` header | ⬜ |
| 24 | JWT anatomy: header.payload.signature, decoding, expiry. Signed ≠ encrypted! | ⬜ |
| 25 | Login flow: POST credentials → receive token → store it (localStorage vs httpOnly cookie tradeoffs) | ⬜ |
| 26 | Axios interceptors: auto-attach `Bearer` token, handle 401/403 | ⬜ |
| 27 | Role-based access in the UI: read the role claim, render manager vs waiter views | ⬜ |
| 28 | Protected routes & route guards; redirect back after login | ⬜ |

### Part F — State Management

| # | Lesson | Status |
|---|--------|--------|
| 29 | Server state vs client state — the idea that changes everything | ⬜ |
| 30 | TanStack Query I: `useQuery`, query keys, caching, `staleTime` | ⬜ |
| 31 | TanStack Query II: `useMutation` & cache invalidation | ⬜ |
| 32 | Zustand: a tiny global store (auth session + UI preferences) | ⬜ |
| 33 | Choosing the tool: Query vs Zustand vs Context vs local state | ⬜ |

### Part G — Browser Storage & Offline

| # | Lesson | Status |
|---|--------|--------|
| 34 | localStorage & sessionStorage — API, limits, gotchas | ⬜ |
| 35 | IndexedDB: object stores & transactions (via `idb` or Dexie) | ⬜ |
| 36 | Offline-first basics & optimistic updates — menu still readable offline | ⬜ |

### Part H — Senior-Level Architecture

| # | Lesson | Status |
|---|--------|--------|
| 37 | Feature-based folder structure; api / hooks / components layers | ⬜ |
| 38 | Error boundaries & global error handling | ⬜ |
| 39 | Performance: code splitting, lazy routes, list virtualization | ⬜ |
| 40 | Env config, API client abstraction & frontend security (XSS, token theft) | ⬜ |
| 41 | Reusable patterns: compound components & headless UI thinking | ⬜ |
| 42 | **Capstone:** role-aware restaurant dashboard, end-to-end | ⬜ |

## Notes

- **Hooks Lab rule:** every hook is an experiment, not a lecture. Format:
  predict the output → run it → break it on purpose (stale closure,
  missing dep, no memo) → explain why. React DevTools "highlight renders"
  is used to *see* each hook's effect.
- DevTools lessons are hands-on: we inspect traffic from OUR FastAPI
  backend, not abstract examples. Every header lesson ends with "find it
  in the Network tab."
- JWT is **signed, not encrypted** — the payload is readable by anyone.
  Reinforce early: never put secrets in a token.
- "Hiding a button is not security": UI role-checks are for UX only; the
  backend (Phase 5 dependencies) is the real enforcement. Repeat often.
- TanStack Query handles *server* state; Zustand handles *client* state.
  A common senior-level insight beginners miss — never mirror API data
  into Zustand.
- IndexedDB is low-level and awkward; we use a thin wrapper (`idb`/Dexie)
  and inspect data in the Application tab.
- Each lesson keeps the Phase 1 format: concept → tiny example →
  "predict what happens" → exercise → connect to the real project.

## Common Mistakes to Watch For

- `=` vs `===` in conditions (JS: always `===`)
- Forgetting `await` — printing a `Promise` instead of the data
- Mutating state directly (`items.push(...)`) instead of the setter
- Missing `key` prop, or using array index as key on editable lists
- `useEffect` missing dependencies, or infinite loops from object deps
- Reaching for `useMemo`/`useCallback` everywhere — measure first,
  memoize only proven hotspots
- Saving the token to localStorage but not into React state — UI never
  re-renders after login
- Assuming the JWT payload is secret (it's just base64)
- Confusing **401** (not logged in) with **403** (logged in, not allowed)
- Relying on hidden UI for security — backend must still enforce roles
- Mirroring server data into Zustand (duplicates the Query cache)
- Debugging CORS in the frontend — it's enforced by the browser and
  fixed on the backend

## Phase 7 Completion Checklist

- [ ] Can explain what every core hook does and demo one experiment
      where each misbehaves
- [ ] Can read any request in the Network tab: URL, method, status,
      request & response headers
- [ ] Can explain what an HTTP header is and name five common ones
- [ ] Can explain session-cookie auth vs Bearer-token auth
- [ ] Can decode a JWT and explain each of its three parts
- [ ] Can explain why a hidden "admin" button is not real security
- [ ] Can wire login → token storage → `Authorization` header →
      protected route
- [ ] Can render different UI per role using the JWT role claim
- [ ] Can write a `useQuery` and a `useMutation` with invalidation
- [ ] Can build a Zustand store — and say when NOT to use one
- [ ] Can create/read records in IndexedDB and find them in DevTools
- [ ] Can describe the project's folder architecture and why it's
      layered that way
