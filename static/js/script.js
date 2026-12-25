document.addEventListener("DOMContentLoaded", () => {
    const header = document.querySelector(".header");
    const menuToggle = document.getElementById("menuToggle");
    const navigation = document.getElementById("navigation");

    // 1. Mobile Navigation Toggle
    if (menuToggle && navigation) {
        const closeNav = () => {
            navigation.classList.remove("active");
            menuToggle.classList.remove("open");
            menuToggle.setAttribute("aria-expanded", "false");
        };

        menuToggle.addEventListener("click", (e) => {
            e.stopPropagation();
            const isOpen = navigation.classList.toggle("active");
            menuToggle.classList.toggle("open", isOpen);
            menuToggle.setAttribute("aria-expanded", String(isOpen));
        });

        navigation.querySelectorAll("a").forEach((link) => {
            link.addEventListener("click", closeNav);
        });

        document.addEventListener("click", (e) => {
            if (!navigation.contains(e.target) && !menuToggle.contains(e.target)) {
                closeNav();
            }
        });
    }

    // 2. Subtle Header Elevation on Scroll
    if (header) {
        const updateHeaderShadow = () => {
            header.style.boxShadow =
                window.scrollY > 20 ? "0 6px 24px rgba(17, 42, 36, 0.08)" : "none";
        };
        updateHeaderShadow();
        window.addEventListener("scroll", updateHeaderShadow, { passive: true });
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
                const name = (card.dataset.name || "").toLowerCase();
                const category = (card.dataset.category || "").toLowerCase().trim();
                const desc = (card.dataset.desc || "").toLowerCase();

                const matchesCategory = activeCategory === "all" || category === activeCategory;
                const matchesSearch =
                    !query ||
                    name.includes(query) ||
                    category.includes(query) ||
                    desc.includes(query);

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
                activeCategory = (btn.dataset.filter || "all").toLowerCase().trim();
                filterBrands();
            });
        });

        filterBrands();
    }
});
