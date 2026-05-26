document.addEventListener("DOMContentLoaded", () => {
    const sectionLinks = Array.from(document.querySelectorAll("[data-section-link]"));
    const sections = Array.from(document.querySelectorAll(".lesson__header[id], .section[id]"));

    if (sectionLinks.length === 0 || sections.length === 0) {
        return;
    }

    const getLinkUrl = (link) => new URL(link.href, window.location.origin);

    const isCurrentPageLink = (linkUrl) => linkUrl.pathname === window.location.pathname;

    const setActiveSection = (sectionId) => {
        sectionLinks.forEach((link) => {
            const linkUrl = getLinkUrl(link);
            const isActive = isCurrentPageLink(linkUrl) && linkUrl.hash === `#${sectionId}`;

            link.classList.toggle("is-active", isActive);

            if (isActive) {
                const group = link.closest("details");

                if (group) {
                    group.open = true;
                }
            }
        });
    };

    const getSectionFromHash = () => {
        const sectionId = window.location.hash.replace("#", "");
        return sections.find((section) => section.id === sectionId);
    };

    const getVisibleSection = () => {
        const topOffset = 130;
        let activeSection = sections[0];

        sections.forEach((section) => {
            if (section.getBoundingClientRect().top <= topOffset) {
                activeSection = section;
            }
        });

        return activeSection;
    };

    const updateFromHash = () => {
        const section = getSectionFromHash() || sections[0];
        setActiveSection(section.id);
    };

    let ticking = false;

    const updateFromScroll = () => {
        if (ticking) {
            return;
        }

        ticking = true;

        window.requestAnimationFrame(() => {
            const section = getVisibleSection();
            setActiveSection(section.id);
            ticking = false;
        });
    };

    sectionLinks.forEach((link) => {
        link.addEventListener("click", () => {
            const linkUrl = getLinkUrl(link);

            if (isCurrentPageLink(linkUrl) && linkUrl.hash) {
                setActiveSection(linkUrl.hash.replace("#", ""));
            }
        });
    });

    updateFromHash();

    window.addEventListener("hashchange", updateFromHash);
    window.addEventListener("scroll", updateFromScroll, { passive: true });
});
