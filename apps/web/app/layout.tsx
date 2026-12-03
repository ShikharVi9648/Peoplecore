import type { Metadata } from 'next';
import './style.css';
export const metadata: Metadata = { title: 'PeopleCore', description: 'Synthetic workforce operations portal' };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
