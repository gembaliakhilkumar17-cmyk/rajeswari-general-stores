document.addEventListener("DOMContentLoaded", () => {
    const header = document.querySelector(".header");
    const menuToggle = document.getElementById("menuToggle");
    const navigation = document.getElementById("navigation");

    // 1. Mobile Navigation Toggle
    if (menuToggle && navigation) {
        menuToggle.addEventListener("click", () => {
            const isOpen = navigation.classList.toggle("active");
            menuToggle.classList.toggle("open", isOpen);
            menuToggle.setAttribute("aria-expanded", isOpen);
        });

        navigation.querySelectorAll("a").forEach(link => {
            link.addEventListener("click", () => {
                navigation.classList.remove("active");
                menuToggle.classList.remove("open");
                menuToggle.setAttribute("aria-expanded", "false");
            });
        });
    }

    // 2. Subtle Header Elevation on Scroll
    if (header) {
        window.addEventListener("scroll", () => {
            if (window.scrollY > 20) {
                header.style.boxShadow = "0 6px 24px rgba(17, 42, 36, 0.08)";
            } else {
                header.style.boxShadow = "none";
            }
        });
    }

    // 3. Live Brand Search & Category Filter (Products Page)
    const searchInput = document.getElementById("brandSearch");
    const filterButtons = document.querySelectorAll(".filter-btn");
    const cards = document.querySelectorAll(".catalog-card");
    const noResults = document.getElementById("noResults");

    if (cards.length > 0) {
        let activeCategory = "all";

        const filterBrands = () => {
            const query = searchInput ? searchInput.value.toLowerCase().trim() : "";
            let visibleCount = 0;

            cards.forEach((card) => {
                const name = card.dataset.name || "";
                const category = card.dataset.category || "";
                const desc = card.dataset.desc || "";

                const matchesCategory = activeCategory === "all" || category === activeCategory;
                const matchesSearch = name.includes(query) || category.includes(query) || desc.includes(query);

                if (matchesCategory && matchesSearch) {
                    card.style.display = "flex";
                    visibleCount++;
                } else {
                    card.style.display = "none";
                }
            });

            if (noResults) {
                noResults.style.display = visibleCount === 0 ? "block" : "none";
            }
        };

        if (searchInput) {
            searchInput.addEventListener("input", filterBrands);
        }

        filterButtons.forEach((btn) => {
            btn.addEventListener("click", () => {
                filterButtons.forEach((b) => b.classList.remove("active"));
                btn.classList.add("active");
                activeCategory = btn.dataset.filter;
                filterBrands();
            });
        });
    }
});
