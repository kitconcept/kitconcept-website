import { ConfigType } from '@plone/registry';
import newsSVG from '@plone/volto/icons/news.svg';
import JsonLd from '../components/JsonLd';

export default function install(config: ConfigType) {
  config.settings.supportedLanguages = ['de', 'en'];

  // Clear DSGVO add-on settings so it gets them from the `@site` endpoint
  const dsgvoSettings = config.settings.DSGVOBanner as {
    showBanner?: boolean;
    modules?: Array<string>;
  };
  delete dsgvoSettings.showBanner;
  delete dsgvoSettings.modules;
  delete dsgvoSettings.tracker;
  delete dsgvoSettings.privacy_url;
  config.settings.controlPanelsIcons['dsgvo-settings'] = newsSVG;

  // Volto Light Theme Configuration
  config.settings.siteHeader = true;
  config.settings.siteLabel = 'Site';

  // RSS feeds (@plone-collective/volto-rss-provider): advertise the feed of
  // every content with a listing block (served at `<path>/rss.xml`) with a
  // `<link rel="alternate" type="application/rss+xml">` in the page head.
  config.settings.rssFeed = {
    ...config.settings.rssFeed,
    autoDiscovery: true,
  };

  // expand JSON-LD with every content request
  config.settings.apiExpanders = [
    ...config.settings.apiExpanders,
    { match: '', GET_CONTENT: ['jsonld'] },
  ];

  config.settings.appExtras = [
    ...config.settings.appExtras,
    {
      match: '',
      component: JsonLd,
    },
  ];

  return config;
}
