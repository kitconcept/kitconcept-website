import type { APIRequestContext, Page } from '@playwright/test';
import { createContent } from './content';
import { expect, test } from './test';

// RSS feeds (@plone-collective/volto-rss-provider + rss_provider): every
// content with a listing block that has a query serves `<path>/rss.xml`, built
// by an express middleware of the frontend, and advertises it in the head
// (`config.settings.rssFeed.autoDiscovery`).

const TITLE_BLOCK = 'b1a6c0de-0000-4000-8000-000000000001';
const LISTING_BLOCK = 'b1a6c0de-0000-4000-8000-000000000002';

const NEWS_LISTING = {
  '@type': 'listing',
  querystring: {
    query: [
      {
        i: 'portal_type',
        o: 'plone.app.querystring.operation.selection.any',
        v: ['News Item'],
      },
    ],
    sort_on: 'effective',
    sort_order: 'descending',
  },
};

function withNewsListing(body: Record<string, unknown>) {
  return {
    ...body,
    blocks: {
      [TITLE_BLOCK]: { '@type': 'title' },
      [LISTING_BLOCK]: NEWS_LISTING,
    },
    blocks_layout: { items: [TITLE_BLOCK, LISTING_BLOCK] },
  };
}

function feedLink(page: Page) {
  return page.locator('head link[rel="alternate"][type="application/rss+xml"]');
}

async function getFeed(request: APIRequestContext, path: string) {
  const response = await request.get(`${path}/rss.xml`);
  return { response, xml: await response.text() };
}

test.describe('RSS feeds', () => {
  test.beforeEach(async ({ page }) => {
    await createContent(page, {
      contentType: 'News Item',
      contentId: 'first-news',
      contentTitle: 'First News',
      contentDescription: 'First news description',
      transition: 'publish',
    });
    await createContent(page, {
      contentType: 'News Item',
      contentId: 'second-news',
      contentTitle: 'Second News',
      transition: 'publish',
    });
    await createContent(page, {
      contentType: 'News Item',
      contentId: 'private-news',
      contentTitle: 'Private News',
    });
  });

  test('a page with a listing block serves its results as RSS', async ({
    page,
  }) => {
    await createContent(page, {
      contentType: 'Document',
      contentId: 'news',
      contentTitle: 'News',
      contentDescription: 'All our news',
      transition: 'publish',
      bodyModifier: withNewsListing,
    });

    const { response, xml } = await getFeed(page.request, '/news');

    expect(response.status()).toBe(200);
    expect(response.headers()['content-type']).toContain('application/rss+xml');
    expect(xml).toContain('<rss');
    // the channel is the page itself
    expect(xml).toContain('<title><![CDATA[News]]></title>');
    expect(xml).toContain(
      '<description><![CDATA[All our news]]></description>',
    );
    // the items are the results of the listing block
    expect(xml).toContain('First News');
    expect(xml).toContain('First news description');
    expect(xml).toContain('Second News');
    expect(xml).toMatch(/<link>[^<]*\/first-news<\/link>/);
    expect(xml).toMatch(/<atom:link href="[^"]*\/news\/rss\.xml"/);
  });

  test('anonymous readers only get published items', async ({ page }) => {
    await createContent(page, {
      contentType: 'Document',
      contentId: 'news',
      contentTitle: 'News',
      transition: 'publish',
      bodyModifier: withNewsListing,
    });

    const { xml } = await getFeed(page.request, '/news');

    expect(xml).toContain('First News');
    expect(xml).not.toContain('Private News');
  });

  test('the feed of a private page is unauthorized for anonymous readers', async ({
    page,
  }) => {
    await createContent(page, {
      contentType: 'Document',
      contentId: 'news',
      contentTitle: 'News',
      bodyModifier: withNewsListing,
    });

    const { response } = await getFeed(page.request, '/news');

    expect(response.status()).toBe(401);
  });

  test('a page with a listing block advertises its feed', async ({ page }) => {
    await createContent(page, {
      contentType: 'Document',
      contentId: 'news',
      contentTitle: 'News',
      transition: 'publish',
      bodyModifier: withNewsListing,
    });

    await page.goto('/news');

    await expect(feedLink(page)).toHaveCount(1);
    await expect(feedLink(page)).toHaveAttribute('href', /\/news\/rss\.xml$/);
    await expect(feedLink(page)).toHaveAttribute('title', 'RSS Feed');
  });

  test('a page without a listing block has no feed', async ({ page }) => {
    await createContent(page, {
      contentType: 'Document',
      contentId: 'about',
      contentTitle: 'About',
      transition: 'publish',
    });

    await page.goto('/about');
    await expect(
      page.getByRole('heading', { name: 'About', level: 1 }),
    ).toBeVisible();
    await expect(feedLink(page)).toHaveCount(0);

    const { response } = await getFeed(page.request, '/about');
    expect(response.status()).toBe(404);
  });

  test('an RSS Feed content truncates titles and descriptions', async ({
    page,
  }) => {
    await createContent(page, {
      contentType: 'rss_feed',
      contentId: 'feed',
      contentTitle: 'Our feed of news',
      contentDescription: 'Everything that happens at our company',
      transition: 'publish',
      bodyModifier: (body) => ({
        ...withNewsListing(body),
        max_title_length: 5,
        max_description_length: 10,
      }),
    });

    const { response, xml } = await getFeed(page.request, '/feed');

    expect(response.status()).toBe(200);
    // channel
    expect(xml).toContain('Our f...');
    expect(xml).toContain('Everything...');
    expect(xml).not.toContain('Our feed of news');
    // items
    expect(xml).toContain('First...');
    expect(xml).toContain('First news...');
    expect(xml).not.toContain('First News');
  });
});
