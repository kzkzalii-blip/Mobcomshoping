# دفترچه تغییرات پروژه فروشگاه

## 2026-12-17
### Update README with chapters 4-7 and INTRO
- Added chapters 4-7 to README (payment, validation, templates, utilities)
- Updated INTRO.md with current status and roadmap
- Updated DAILY_TASKS.md with latest work
Files: README.md, INTRO.md, DAILY_TASKS.md

## 2026-12-16
### Security updates S01, S03, S04
- S01: DEBUG=False
- S03: ALLOWED_HOSTS includes haft4.ir
- S04: CSRF_TRUSTED_ORIGINS configured
### Revert README rewrite (back to 3-chapter structure)
- Reverted 59f2638 and 6ff35f3
- Restored original 3-chapter README with A/B/C links

## 2026-12-15
### Domain registered
- haft4.ir registered at nic.ir (1 year, expires 2027-12-12)

## 2026-12-13
### Ads system + improvements
- Added ad models (Ad, AdCategory, AdImage, AdvertiserLedger)
- Added ad views and templates with gallery modal
- Added 30-day auto-expiry and renewal action
- Persian date filter (jdatetime)
- Price formatting (price_dots, to_persian_words)
- Auto image compression on upload
- Removed AdAccessCode from admin, moved to AdvertiserLedger

## 2026-12-10
### Initial project setup
- Django 6.1.4 project with shop app
- Product, Category, Order models
- Admin panel with Jazzmin theme
- Cart (session-based, guest checkout)
- ZarinPal sandbox integration
- GitHub repository with auto-push
