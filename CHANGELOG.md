## 2026-12-28 (Part 3)


### 2026-12-28 — S08 completed (admin URL changed)
- Admin URL changed from `/admin/` to `/panel-koorosh/`
- Verified: old URL `/admin/` returns 404
- Verified: new URL `/panel-koorosh/` returns 302 (redirect to login)
- 20 tests passed

## 2026-12-28 (Part 2)


### 2026-12-28 — S07 completed (package updates)
- pip 26.1.2 → 26.3.1
- idna 3.21 → 3.22
- urllib3 2.8.0 → 2.8.1
- django-jazzmin 4.1.1 → 4.4.0
- Django 6.1.4 was already latest (kept untouched)
- asgiref left unchanged (Django-specific dependency)
- 20 tests passed after update
- Note: jazzmin.W005 warning (AdminLTE 3 → 4 migration) - not critical

## 2026-12-28


### 2026-12-28 — S06 completed
- Verified all 7 Django default middlewares are active
- SecurityMiddleware: YES
- CsrfViewMiddleware: YES
- SessionMiddleware, CommonMiddleware, AuthenticationMiddleware, MessageMiddleware, XFrameOptionsMiddleware: YES



## 2026-12-27

### Security improvements (S01-S05)
- S01: DEBUG=False in settings.py
- S02: SECRET_KEY moved to .env (python-decouple installed, new strong key)
- S03: ALLOWED_HOSTS configured (haft4.ir, 127.0.0.1)
- S04: CSRF_TRUSTED_ORIGINS configured for HTTPS
- S05: check --deploy executed (W009 fixed, 4 HTTPS warnings pending until domain)

### Shop features
- Automated tests: 20 tests (models, validators, filters, views) - all passing
- Music gallery (MusicTrack model, MP3 upload, HTML5 player, download button)
- Music filter link in ads page
- Contact text in ads pages
- Admin approval workflow (is_active=False for new ads, "Approve" action)
- Shop watchdog script (cron every 5 minutes)

### Files added
- shop/watchdog_shop.sh
- shop/tests.py
- .env (not in git)
- 7 README chapters (chapters 4-7 added)

### Files modified
- shop/models.py (MusicTrack, Ad.is_music, Ad.link)
- shop/admin.py (MusicTrackInline, AdImageInline, approve_ads action)
- shop/views.py (music_gallery view, is_active=False on new ads)
- shop/urls.py (music_gallery route)
- shop/templates/shop/ads/create.html (music section, 5MB limit)
- shop/templates/shop/ads/list.html (filter bar)
- shop/templates/shop/ads/detail.html (music player)
- shop/templates/shop/product/list.html (tutorial box)
- mobcomshoping/settings.py (decouple, new SECRET_KEY location)
- .gitignore (.env added)

### Backups
- backup/LAST_HEALTHY_BACKUP.tar.gz (reference version, 53KB)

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
