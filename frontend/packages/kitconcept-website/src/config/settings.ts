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
