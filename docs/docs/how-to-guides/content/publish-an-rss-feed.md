---
myst:
  html_meta:
    description: "Publish an RSS feed of news, events or any other content, so visitors can follow your site in a feed reader."
    keywords: "RSS, feed, feed reader, listing block, RSS Feed content type, autodiscovery, news"
doc_type: how-to
audience: editor
tags: [content, rss, listing]
---

# Publish an RSS feed

This guide shows you how to publish an [RSS](https://en.wikipedia.org/wiki/RSS) feed, so visitors can follow new content of your site in a feed reader such as Feedly, NetNewsWire or Thunderbird.

## How it works

**Every page with a listing block has an RSS feed.** The feed lists the same content as the listing block. You don't need to switch anything on.

- The feed's address is the page's address followed by `/rss.xml`. For a page at `https://www.example.com/news`, the feed is at `https://www.example.com/news/rss.xml`.
- The feed is built when a feed reader requests it, so it is always up to date: publish a new news item, and it's in the feed.
- The page tells browsers and feed readers that it has a feed (*autodiscovery*). Visitors can paste the page's address into their feed reader, and the reader finds the feed by itself.
- A page without a listing block has no feed. Its `/rss.xml` address returns the error *Not Found*.

There are two ways to publish a feed:

| You want                                                                                 | Use                                                          |
| ---------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| A feed of a page that visitors already see, such as your news overview                   | [a page with a listing block](#option-a-a-page-with-a-listing-block) |
| A feed that isn't a page of your site, or with shorter titles and descriptions | [the **RSS Feed** content type](#option-b-an-rss-feed-content)      |

## Prerequisites

- You are logged in with a role that can add and edit content (Editor, Contributor or Site Administrator).

## Option A: a page with a listing block

1. Open the page that should have a feed, for example your news overview, and click **Edit**.
2. Add a **Listing** block, or select the one that's already there.
3. In the block's settings on the right, add at least one **criteria**. For example, select **Type** and then **News Item** for a feed of your news.
4. Choose the **Sort on** field and order. For a news feed, sort on **Effective date**, descending, so the newest items come first.
5. Click **Save**.
6. Publish the page, if it isn't published yet.

The feed is now at the page's address followed by `/rss.xml`.

```{note}
If the page has more than one listing block, the feed uses the **first** listing block that has criteria. Listing blocks without criteria (which list the content of the current folder) never make a feed.
```

## Option B: an RSS Feed content

An **RSS Feed** is a content item that only exists to hold a feed. Use it for a feed that you don't want to show as a page, for example a feed for a partner site, or when titles and descriptions in the feed must be shorter than on your site.

1. Go to the folder where the feed should live, and click **Add** › **RSS Feed**.
2. Enter a **Title** and, in the metadata on the right, a **Summary**. They become the name and the description of the feed in the feed reader.
3. In the listing block, which every RSS Feed has, add the criteria and the sort order, as described in [Option A](#option-a-a-page-with-a-listing-block).
4. Optional: change the limits in the metadata on the right:
   - **Maximum Title Length**: titles that are longer are cut and end with `...`. The default is 150 characters.
   - **Maximum Description Length**: descriptions that are longer are cut and end with `...`. The default is 400 characters.
5. Optional: add **Tags**. They become the categories of the feed.
6. Click **Save**, then publish the RSS Feed.

When you view an RSS Feed, it shows a **Copy Feed link** button, which copies the address of the feed to share it.

## What is in the feed

The feed itself takes these values from the page or RSS Feed:

| In the feed reader | Comes from                                                  |
| ------------------ | ----------------------------------------------------------- |
| Name               | the title                                                   |
| Description        | the summary                                                 |
| Language           | the language of the page                                    |
| Categories         | the tags (RSS Feed only)                                    |
| Date               | the publishing date                                         |

Each entry of the feed takes these values from a result of the listing block:

| In the feed reader | Comes from                                                                         |
| ------------------ | ---------------------------------------------------------------------------------- |
| Title              | the title                                                                          |
| Text               | the summary                                                                        |
| Link               | the address of the content                                                         |
| Date               | the publishing date                                                                |
| Author             | the creators                                                                       |
| Categories         | the tags                                                                           |
| Image              | the preview image or, if there is none, the lead image, in the size *preview*       |

The feed contains as many entries as the listing block shows on its first page. To change that number, change **Items per batch** or **Number of items** in the listing block's settings.

## Who can read a feed

A feed shows the same content as the listing block would show to the reader. Feed readers don't log in, so they only get **published** content. Private content, and content that isn't published yet, is never in a feed for visitors, even though you see it in the feed while you're logged in.

If the page or RSS Feed itself isn't published, feed readers get the error *Unauthorized*.

## Troubleshooting

| Problem                                                     | Solution                                                                                                       |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- |
| `/rss.xml` returns *Not Found*                              | The page has no listing block, or its listing block has no criteria. Add a criteria.                            |
| `/rss.xml` returns *Unauthorized*                           | The page or RSS Feed isn't published. Publish it.                                                              |
| The feed is missing an item                                 | The item isn't published, or doesn't match the criteria of the listing block. Check the listing on the page.    |
| The feed shows a different listing than the one I expected  | The feed uses the first listing block with criteria. Move the listing block for the feed above the others, or use an RSS Feed content. |
| The feed reader doesn't find the feed from the page address | Check that the page has a listing block with criteria. Some readers need the full feed address with `/rss.xml`. |

## Related

- For developers: the feeds are made by the add-ons [`rss-provider`](https://github.com/collective/rss-provider) (backend, **RSS Feed** content type) and [`@plone-collective/volto-rss-provider`](https://github.com/collective/volto-rss-provider) (frontend, builds the feed at `/rss.xml`). Autodiscovery is turned on with `config.settings.rssFeed.autoDiscovery` in [`frontend/packages/kitconcept-website/src/config/settings.ts`](https://github.com/kitconcept/kitconcept-website/blob/main/frontend/packages/kitconcept-website/src/config/settings.ts).
