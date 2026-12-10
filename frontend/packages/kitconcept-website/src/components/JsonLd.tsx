import { useSelector } from 'react-redux';

export default function JsonLd() {
  const data = useSelector(
    (state) => state.content.data?.['@components']?.jsonld?.items,
  );
  if (!data) return null;
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{
        __html: JSON.stringify(data).replace(/</g, '\\u003c'),
      }}
    />
  );
}
