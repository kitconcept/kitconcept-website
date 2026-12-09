import type { APIRequestContext, Page } from '@playwright/test';
import { createContent } from './content';

// Test setup through the REST API, as admin. The API URL is read the same way
// content.ts and login.ts read it.

export function apiURL() {
  const hostname = process.env.BACKEND_HOST || '127.0.0.1';
  const siteId = process.env.SITE_ID || 'plone';
  return process.env.API_PATH || `http://${hostname}:55001/${siteId}`;
}

const AUTHORIZATION = `Basic ${Buffer.from('admin:secret').toString('base64')}`;

const HEADERS = { Accept: 'application/json', Authorization: AUTHORIZATION };

function requestContext(requestOrPage: APIRequestContext | Page) {
  return 'request' in requestOrPage ? requestOrPage.request : requestOrPage;
}

async function checked(
  response: Awaited<ReturnType<APIRequestContext['get']>>,
  what: string,
) {
  if (!response.ok()) {
    throw new Error(
      `${what} failed: ${response.url()} returned ${response.status()} ${response.statusText()}`,
    );
  }
  return response;
}

/** Reads the JSON of the content at `path` (e.g. `/my-page`). */
export async function getContentJSON(
  requestOrPage: APIRequestContext | Page,
  path: string,
) {
  const response = await checked(
    await requestContext(requestOrPage).get(`${apiURL()}${path}`, {
      headers: HEADERS,
    }),
    'getContentJSON',
  );
  return response.json();
}

/**
 * Gives the site root a title and a Text block. The test fixture's root has
 * none, and saving the root edit form then only sends the changed `blocks`,
 * leaving `blocks_layout` empty so that nothing renders.
 */
export async function setRootBlocks(requestOrPage: APIRequestContext | Page) {
  const title = 'a0d4c26a-a12f-4b8a-9d6e-8e2f1f1b6a01';
  const text = 'a0d4c26a-a12f-4b8a-9d6e-8e2f1f1b6a02';
  await checked(
    await requestContext(requestOrPage).patch(`${apiURL()}/`, {
      headers: HEADERS,
      data: {
        blocks: { [title]: { '@type': 'title' }, [text]: { '@type': 'slate' } },
        blocks_layout: { items: [title, text] },
      },
    }),
    'setRootBlocks',
  );
}

// A 1x1 PNG, enough for the image scales Plone renders.
export const IMAGE_PNG_BASE64 =
  'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==';

/**
 * Creates an Image with real image data (`createContent` sends Images
 * without any).
 */
export async function createImage(
  requestOrPage: APIRequestContext | Page,
  {
    contentId = 'my-image',
    contentTitle = 'My Image',
    path = '',
  }: { contentId?: string; contentTitle?: string; path?: string } = {},
) {
  return createContent(requestOrPage, {
    contentType: 'Image',
    contentId,
    contentTitle,
    path,
    bodyModifier: (body) => ({
      ...body,
      image: {
        data: IMAGE_PNG_BASE64,
        encoding: 'base64',
        filename: 'image.png',
        'content-type': 'image/png',
      },
    }),
  });
}
