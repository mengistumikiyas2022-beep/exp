import { lazy, Suspense, useEffect, useState } from 'react';
import { decodeInvite } from './lib/invite';
import Landing from './pages/Landing';

const Create = lazy(() => import('./pages/Create'));
const Invite = lazy(() => import('./pages/Invite'));

type Route = { name: 'landing' } | { name: 'create' } | { name: 'invite'; payload: string; guest: string } | { name: 'broken' };

function parse(hash: string): Route {
  const h = hash.replace(/^#\/?/, '');
  if (h.startsWith('create')) return { name: 'create' };
  if (h.startsWith('i/')) {
    const [payload, ...rest] = h.slice(2).split('&');
    const params = new URLSearchParams(rest.join('&'));
    return { name: 'invite', payload, guest: params.get('to') ?? '' };
  }
  return { name: 'landing' };
}

export default function App() {
  const [route, setRoute] = useState<Route>(() => parse(location.hash));
  useEffect(() => {
    const on = () => {
      setRoute(parse(location.hash));
      if (!location.hash.includes('#details') && !location.hash.includes('#more')) window.scrollTo({ top: 0 });
    };
    window.addEventListener('hashchange', on);
    return () => window.removeEventListener('hashchange', on);
  }, []);

  if (route.name === 'invite') {
    const inv = decodeInvite(route.payload);
    if (!inv) {
      return (
        <div className="broken">
          <h1>This invitation link looks incomplete</h1>
          <p>Part of the link may have been cut off when it was copied. Ask the host to send it again.</p>
          <a className="btn primary" href="#/">Go to Unveil</a>
        </div>
      );
    }
    return (
      <Suspense fallback={<div className="boot" />}>
        <Invite inv={inv} guest={route.guest} />
      </Suspense>
    );
  }
  if (route.name === 'create')
    return (
      <Suspense fallback={<div className="boot" />}>
        <Create />
      </Suspense>
    );
  return <Landing />;
}
