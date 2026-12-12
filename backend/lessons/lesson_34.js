// ============================================================
// LESSON 34 — fetch & Axios: JS talks to your API
// ============================================================
//
// GOAL
//   fetch is JavaScript's built-in way to send HTTP requests —
//   the same job as curl (lesson_29), but inside code.
//   Axios is a popular library that wraps fetch and removes
//   its sharp edges.
//
// RUN IT
//   node lesson_34.js     (needs the API running — it'll find it)
//
// ANALOGY
//   fetch = the waiter who takes your order and COMES BACK
//   later. When you place the order you don't get food — you
//   get a PROMISE of food ("ticket #42"). Two waits:
//     1. wait for the ticket      -> fetch() resolves
//     2. wait to read the ticket  -> .json() resolves
// ============================================================


// --- find the Deeps Cafe API (any app can own a port) --------
async function findApi() {
  for (const port of [8000, 8001, 8080]) {
    try {
      const res = await fetch(`http://localhost:${port}/`);
      if ((await res.text()).includes("Deeps Cafe"))
        return `http://localhost:${port}`;
    } catch { /* port closed — keep looking */ }
  }
  return null;
}


async function main() {
  const BASE = await findApi();
  if (!BASE) {
    console.log("Deeps Cafe API not found on 8000/8001/8080.\n" +
      "Start it: cd backend && ../.venv/bin/uvicorn main:app --reload --port 8001");
    return;
  }
  console.log(`(found Deeps Cafe API at ${BASE})`);

  // ----------------------------------------------------------
  // PART 1 — fetch: the two waits
  // ----------------------------------------------------------

  // fetch() returns a PROMISE — the ticket, not the food.
  const promise = fetch(`${BASE}/`);
  console.log("\nfetch() alone gives:", promise.constructor.name);  // PREDICT #1

  const res = await promise;            // WAIT 1: response headers arrive
  // res is the RESPONSE OBJECT — the body hasn't been read yet.
  const data = await res.json();        // WAIT 2: read the body as JSON
  console.log("after two awaits:", data);

  // The usual one-liner:
  const menu = await (await fetch(`${BASE}/menu`)).json();
  console.log("menu items:", menu.length);

  // ----------------------------------------------------------
  // PART 2 — the trap: fetch does NOT throw on errors
  // ----------------------------------------------------------
  // A 404 is a perfectly fine HTTP RESPONSE — the request
  // succeeded, the answer is just "not found". fetch resolves.
  const missing = await fetch(`${BASE}/menu/999`);
  console.log("\n404 check:", missing.status, "| res.ok =", missing.ok); // PREDICT #2

  // So YOU check:  if (!res.ok) -> handle it yourself.

  // ----------------------------------------------------------
  // PART 3 — POST with fetch
  // ----------------------------------------------------------
  const post = await fetch(`${BASE}/menu`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },   // the -H flag!
    body: JSON.stringify({                            // the -d flag!
      name: "Fetch Fries", price: 99, stock: 15,
      category: "Fast Food", is_available: true,
    }),
  });
  const added = (await post.json()).added;
  console.log("\nPOST created:", added);
  await fetch(`${BASE}/menu/${added.item_id}`, { method: "DELETE" }); // tidy up

  // ----------------------------------------------------------
  // PART 4 — Axios: same job, fewer sharp edges
  // ----------------------------------------------------------
  // To run this part:  cd backend/lessons && npm install axios
  // (npm = Node's pip. That one line is also your exercise.)
  const axios = await import("axios").then(m => m.default).catch(() => null);

  if (!axios) {
    console.log("\n(axios not installed — run: npm install axios, then rerun)");
  } else {
    // 1. res.data — no .json() step, body is already parsed
    const r = await axios.get(`${BASE}/menu`);
    console.log("\naxios .data:", r.data.length, "items");

    // 2. axios DOES throw on non-2xx — no res.ok checking needed
    try {
      await axios.get(`${BASE}/menu/999`);
    } catch (err) {
      console.log("axios threw on 404:", err.response.status); // PREDICT #3
    }

    // 3. an INSTANCE: pre-set the base URL once (Phase 7 lesson 19)
    const api = axios.create({ baseURL: BASE });
    const item = await api.get("/menu/1");             // just the path!
    console.log("instance GET:", item.data.name);

    // 4. POST: pass the object — no JSON.stringify, no headers
    const made = await api.post("/menu", {
      name: "Axios Appam", price: 120, stock: 8,
      category: "Breakfast", is_available: true,
    });
    await api.delete(`/menu/${made.data.added.item_id}`);   // tidy up
  }

  // ----------------------------------------------------------
  // PART 5 — the cheat sheet + CORS
  // ----------------------------------------------------------
  //
  //   | task            | fetch                    | axios            |
  //   |-----------------|--------------------------|------------------|
  //   | GET             | fetch(url).then(r=>r.json())| axios.get(url) |
  //   | body is...      | res.json() (a promise!)  | res.data         |
  //   | POST body       | JSON.stringify + headers | plain object     |
  //   | throws on 404?  | NO — check res.ok        | YES — try/catch  |
  //   | baseURL config  | none                     | axios.create()   |
  //
  // CORS: when REACT (browser) calls this API, the browser
  // blocks it unless the server sends an allow header.
  // Node doesn't enforce CORS — that's why this file "just
  // works". The fix lives on the BACKEND: CORSMiddleware —
  // which is literally the middleware idea from lesson_31.
}

main();


// ------------------------------------------------------------
// EXERCISES
// ------------------------------------------------------------
// EXERCISE 1 — write it: fetch GET /menu?category=Beverage and
//   console.log only the item NAMES (map over the array).
//
// EXERCISE 2 — handle the unhappy path:
//   fetch GET /menu/999 and print "not found" ONLY when
//   res.ok is false — no crash allowed.
//
// EXERCISE 3 — POST /order {"product_name":"Burger","quantity":2}
//   with fetch. Print the response. Then do the same call with
//   axios after npm install axios. Which was less typing?
//
// EXERCISE 4 — DevTools bridge: open a browser, press F12,
//   run `await fetch("http://localhost:8001/menu")` in the
//   Console — now find it in the Network tab like any request.
//   (Phase 7 Part C makes this a habit.)

// ============================================================
// ANSWERS
// ============================================================
// #1  "Promise" — fetch hands you the ticket, not the food.
// #2  status 404, res.ok false — and NO error thrown. fetch
//     only throws when the network itself fails (server down).
// #3  axios threw on 404: 404 — axios treats any non-2xx as an
//     exception, so try/catch is your error path.
