import { setup_gift_form } from "./gift_form.js";
import { setup_letter_form } from "./letter_form.js";

const content = document.querySelector("#content");
const menu = document.querySelector(".site-nav");
const scroll_positions = new Map();
history.scrollRestoration = "manual";
let displayed_page = location.pathname + location.search;
let loading = false;
let queued_history_url = null;

async function show_page(url, options = {}, from_history = false) {
    if (loading) {
        if (from_history) {
            queued_history_url = url;
        }
        return;
    }

    loading = true;
    scroll_positions.set(displayed_page, window.scrollY);
    content.setAttribute("aria-busy", "true");
    try {
        const response = await fetch(url, { ...options, mode: "same-origin" });
        const html = await response.text();
        if (queued_history_url) {
            return;
        }

        const page = new DOMParser().parseFromString(html, "text/html");
        const next_content = page.querySelector("#content");
        const next_menu = page.querySelector(".site-nav");
        if (!next_content || !next_menu) {
            throw new Error("Workshop page missing from the response");
        }

        const next_url = new URL(response.url);
        if (next_url.href !== location.href) {
            if (from_history) {
                history.replaceState(null, "", next_url);
            } else {
                history.pushState(null, "", next_url);
            }
        }

        displayed_page = next_url.pathname + next_url.search;
        document.title = page.title;
        menu.replaceChildren(...next_menu.childNodes);
        content.replaceChildren(...next_content.childNodes);
        setup_gift_form();
        setup_letter_form();
        const scroll_y = from_history ? scroll_positions.get(displayed_page) ?? 0 : 0;
        window.scrollTo(0, scroll_y);
        content.focus({ preventScroll: true });
    } catch (error) {
        if (!queued_history_url) {
            const notice = document.createElement("p");
            notice.className = "notice notice-error navigation-error";
            notice.setAttribute("role", "alert");
            notice.textContent = options.method === "POST"
                ? "Страницата не се обнови. Опреснете я, за да проверите записа."
                : "Страницата не се зареди. Опитайте отново.";
            content.querySelector(".navigation-error")?.remove();
            content.prepend(notice);
            window.scrollTo(0, 0);
            console.error(error);
        }
    } finally {
        loading = false;
        content.removeAttribute("aria-busy");
        if (queued_history_url) {
            const next_url = queued_history_url;
            queued_history_url = null;
            show_page(next_url, {}, true);
        }
    }
}

document.addEventListener("click", (event) => {
    if (event.defaultPrevented || event.button !== 0 || event.ctrlKey
        || event.metaKey || event.shiftKey || event.altKey) {
        return;
    }

    const link = event.target.closest?.("a[href]");
    if (!link || link.hasAttribute("download") || (link.target && link.target !== "_self")) {
        return;
    }

    const url = new URL(link.href);
    if (url.origin !== location.origin || url.hash) {
        return;
    }

    event.preventDefault();
    show_page(url);
});

content.addEventListener("submit", (event) => {
    const form = event.target;
    const url = new URL(form.action);
    if (event.defaultPrevented || form.target || url.origin !== location.origin
        || form.enctype !== "application/x-www-form-urlencoded") {
        return;
    }

    const method = form.method.toUpperCase();
    const fields = new URLSearchParams(new FormData(form, event.submitter));
    event.preventDefault();
    if (method === "GET") {
        url.search = fields.toString();
        show_page(url);
    } else {
        show_page(url, { method, body: fields });
    }
});

window.addEventListener("popstate", () => {
    if (location.pathname + location.search !== displayed_page || loading) {
        show_page(new URL(location.href), {}, true);
    }
});

setup_gift_form();
setup_letter_form();
