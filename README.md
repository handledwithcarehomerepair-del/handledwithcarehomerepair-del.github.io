# Handled With Care Home Repair website

## Future website edits

- Add a photo of Jon on the job to the About me section (Pages CMS > About me > Photo). The space for it comes back on its own once a photo is added.

## Changing text and photos (no code)

1. Go to https://app.pagescms.org and sign in with GitHub.
2. Open this repository.
3. Pick a section on the left: Business info & contact, Services, About me, Gallery, Reviews, Credentials, FAQ.
4. Change what you need, upload photos, and click **Save**.
5. The live site updates on its own in a minute or two.

When the site is ready for customers, open **Business info & contact** and turn off **Show "draft preview" banner**.

## Where things live

- `index.html`: the page design and layout. Change only if you are comfortable with HTML.
- `_data/*.yml`: all the text, one file per section. Pages CMS edits these.
- `assets/uploads/`: photos uploaded through Pages CMS.
- `.pages.yml`: tells Pages CMS which fields to show.

## Happy client counter

In Pages CMS open **Happy client counter** and type your total of paid invoices from FieldVibe. The Reviews section shows the highest milestone reached (100, 500, 1,000 and so on), with a "+" once you pass it. Nothing shows before the first milestone.

## Google reviews

The Reviews section shows only 5-star reviews. They come from two places:

- **Your Google Business Profile**, copied in once a day by `.github/workflows/google-reviews.yml` into `_data/google_reviews.json`. Nothing to type.
- **Reviews you add by hand** in Pages CMS under **Reviews** (for example from a text or email). Leave Stars empty for 5.

To turn on the daily copy from Google (one time, about 10 minutes):

1. Sign in to https://console.cloud.google.com with handledwithcarehomerepair@gmail.com and make a project.
2. Turn on **Places API (New)**. Google asks for a billing account, but this site makes about 30 calls a month, well inside Google's free monthly allowance. To be certain of no charge, set a quota of 50 requests per day under APIs & Services > Places API (New) > Quotas.
3. Make an API key (APIs & Services > Credentials) and restrict it to Places API (New).
4. Find your Place ID with https://developers.google.com/maps/documentation/places/web-service/place-id (search the business name; it starts with `ChIJ`).
5. In this GitHub repository open Settings > Secrets and variables > Actions and add two secrets: `GOOGLE_PLACES_API_KEY` and `GOOGLE_PLACE_ID`.
6. Open the Actions tab, pick **Update Google reviews**, and click **Run workflow**.

Google shares up to 5 reviews at a time, so the site keeps the ones it has already copied and adds new ones as they come (up to 12 shown).
