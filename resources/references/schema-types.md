<!-- Updated: 2026-12-12 -->
# Schema.org Types — Status & Recommendations

Check the [Google feature gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) and [structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) alongside the vocabulary. Valid Schema.org markup can describe the page without qualifying for a Google enhancement.

## Format Preference
Prefer **JSON-LD** (`<script type="application/ld+json">`) for new implementations because Google says it is usually easiest to implement and maintain at scale.

Google supports JSON-LD, Microdata, and RDFa when valid and properly implemented for the relevant feature. Do not claim structured data is special AI markup or guarantees generative AI visibility.

---

## Candidate types for matching content

| Type | Use Case | Key Properties |
|------|----------|----------------|
| Organization | Company info | name, url, logo, contactPoint, sameAs |
| LocalBusiness | Physical businesses | name, address, telephone, openingHours, geo, priceRange |
| SoftwareApplication | Desktop/mobile apps | name, operatingSystem, applicationCategory, offers, aggregateRating |
| WebApplication | Browser-based SaaS | name, applicationCategory, offers, browserRequirements, featureList |
| Product | Physical/digital products | name, image, description, sku, brand, offers, review |
| Offer | Pricing | price, priceCurrency, availability, url, validFrom |
| Service | Service businesses | name, provider, areaServed, description, offers |
| Article | Blog posts, news | headline, author, datePublished, dateModified, image, publisher |
| BlogPosting | Blog content | Same as Article + blog-specific context |
| NewsArticle | News content | Same as Article + news-specific context |
| Review | Individual reviews | reviewRating, author, itemReviewed, reviewBody |
| AggregateRating | Rating summaries | ratingValue, reviewCount, bestRating, worstRating |
| BreadcrumbList | Navigation | itemListElement with position, name, item |
| WebSite | Home page | name, url, alternateName for [site name preferences](https://developers.google.com/search/docs/appearance/site-names) |
| Dataset | Data collection landing page | name, description and [Dataset Search metadata](https://developers.google.com/search/docs/appearance/structured-data/dataset) |
| WebPage | Page-level | name, description, datePublished, dateModified |
| Person | Author/team | name, jobTitle, url, sameAs, image, worksFor |
| ContactPage | Contact pages | name, url |
| VideoObject | Video content | name, description, thumbnailUrl, uploadDate, duration, contentUrl |
| ImageObject | Image content | contentUrl, caption, creator, copyrightHolder |
| Event | Events | name, startDate, endDate, location, organizer, offers |
| JobPosting | Job listings | title, description, datePosted, hiringOrganization, jobLocation |
| Course | Educational content | name, description, provider, hasCourseInstance |
| DiscussionForumPosting | Forum threads | headline, author, datePublished, text, url |
| ProductGroup | Variant products | name, productGroupID, variesBy, hasVariant |
| ProfilePage | Author/creator profiles | mainEntity (Person), name, url, description, sameAs |

---

## Retired Google features

| Type | Status | Since | Notes |
|------|--------|-------|-------|
| FAQPage | Rich results fully removed | May 7, 2026 | Deprecation notice added to Google docs; FAQ rich results no longer shown for any site (the 2023 gov/healthcare carve-out is gone). Search Console FAQ report and Rich Results Test support removed June 2026; Search Console API data removal August 2026. FAQPage remains a valid Schema.org type — existing markup is harmless but earns nothing. Google states rankings are unaffected. |
| HowTo | Rich results fully removed | September 2023 | Google stopped showing how-to rich results |
| SpecialAnnouncement | Deprecated | July 31, 2025 | COVID-era schema, no longer processed |
| CourseInfo | Retired from rich results | June 2025 | Merged into Course |
| EstimatedSalary | Retired from rich results | June 2025 | No longer displayed |
| LearningVideo | Retired from rich results | June 2025 | Use VideoObject instead |
| ClaimReview | Retired from rich results | June 2025 | Fact-check markup no longer generates rich results |
| VehicleListing | Retired from rich results | June 2025 | Vehicle listing structured data discontinued |
| Practice Problem | Retired from rich results | Late 2025 | Educational practice problems no longer displayed |

## Product pages and returns

Distinguish [merchant listings and product snippets](https://developers.google.com/search/docs/appearance/structured-data/product) before checking properties. In an [organisation return policy](https://developers.google.com/search/docs/appearance/structured-data/return-policy), `applicableCountry` describes where the policy applies. The recommended `returnPolicyCountry` instead names the destination for returns.

## Validation Checklist

For any schema block, verify:

1. ✅ `@context` is `"https://schema.org"` (not http)
2. ✅ `@type` is a valid, non-deprecated type
3. ✅ All required properties are present
4. ✅ Property values match expected data types
5. ✅ No placeholder text (e.g., "[Business Name]")
6. ✅ URLs are absolute, not relative
7. ✅ Dates are in ISO 8601 format
8. ✅ Images have valid URLs

## Testing Tools

- [Google Rich Results Test](https://search.google.com/test/rich-results)
- [Schema.org Validator](https://validator.schema.org/)
