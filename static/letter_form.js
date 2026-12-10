export function setup_letter_form() {
    const letter_form = document.querySelector(".letter-form");
    if (!letter_form) {
        return;
    }
    const wish_inputs = letter_form.querySelectorAll('input[name="gift_ids"]');
    const count_label = letter_form.querySelector(".letter-count");
    const wish_limit = Number(letter_form.dataset.wishLimit);

    function update_wish_count() {
        let checked = 0;
        for (const input of wish_inputs) {
            if (input.checked && !input.disabled) {
                checked += 1;
            }
        }

        count_label.textContent = `Избрани: ${checked} от ${wish_limit}`;
        count_label.classList.toggle("over-limit", checked > wish_limit);
    }

    letter_form.addEventListener("change", update_wish_count);
    update_wish_count();
    count_label.hidden = false;
}
