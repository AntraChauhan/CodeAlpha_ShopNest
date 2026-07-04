document.addEventListener("DOMContentLoaded", function () {

    // Welcome message
    console.log("Welcome to ShopNest");

    // Confirm before placing order
    const checkoutForm = document.querySelector(".checkout-layout form");

    if (checkoutForm) {

        checkoutForm.addEventListener("submit", function (event) {

            const confirmOrder = confirm(
                "Are you sure you want to place this order?"
            );

            if (!confirmOrder) {
                event.preventDefault();
            }

        });

    }

    // Confirm before removing product
    document.querySelectorAll('form[action*="remove"]').forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const removeItem = confirm(
                "Do you really want to remove this product from your cart?"
            );

            if (!removeItem) {
                event.preventDefault();
            }

        });

    });

    // Product Search
    const searchInput = document.querySelector(".search-box");

    if (searchInput) {

        searchInput.addEventListener("keyup", function () {

            const value = this.value.toLowerCase();

            document.querySelectorAll(".product-card").forEach(function (card) {

                const text = card.innerText.toLowerCase();

                if (text.includes(value)) {
                    card.style.display = "block";
                } else {
                    card.style.display = "none";
                }

            });

        });

    }

});