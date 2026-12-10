export function setup_gift_form() {
    const detail_fields = document.querySelectorAll("[data-gift-category]");
    if (!detail_fields.length) {
        return;
    }
    const category_select = document.querySelector("#category");

    function update_detail_fields() {
        for (const field of detail_fields) {
            const input = field.querySelector("input");
            const selected = field.dataset.giftCategory === category_select.value;
            field.hidden = !selected;
            input.disabled = !selected;
            input.required = selected;
        }
    }

    category_select.addEventListener("change", update_detail_fields);
    update_detail_fields();
}
