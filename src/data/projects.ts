export interface Project {
  slug: string;
  name: string;
  /** One sentence, for cards */
  summary: string;
  /** Paragraphs for a full-width product band */
  story?: string[];
  image: string;
  width: number;
  height: number;
  imageAlt: string;
  href?: string;
  linkLabel?: string;
  stack?: string;
  status?: string;
}

export const nowNextLater: Project = {
  slug: 'nownextlater',
  name: 'NowNextLater',
  summary: 'A daily planner for what is happening now, what is next and what can wait, made and hosted in Europe.',
  story: [
    'A daily planner for what is happening now, what is next and what can wait. It is made and hosted in Europe, with no Big Tech anywhere in the stack.',
    'The assistant takes text, voice or a photo and suggests changes. Nothing changes until you approve.',
  ],
  image: '/images/nownextlater.svg',
  width: 450,
  height: 340,
  imageAlt: 'Three fanned sheets, the front one a to-do list with its first item ticked',
  href: 'https://nownextlater.eu/',
  linkLabel: 'Visit nownextlater.eu',
};

export const otisAndLeah: Project = {
  slug: 'otis-and-leah',
  name: 'Otis and Leah',
  summary: 'A shared weekly planner for couples.',
  story: [
    'A shared weekly planner for couples. Capture something in a sentence, a voice note or a photo, and get a reminder at the right moment.',
    'Every Sunday it proposes a plan for the week ahead.',
  ],
  image: '/images/otis-and-leah.svg',
  width: 450,
  height: 340,
  imageAlt: 'Two people in front of a shared week calendar',
  status: 'In development',
};

export const sideProjects: Project[] = [
  {
    slug: 'also-on-signal',
    name: 'Also on Signal / Ook op Signal',
    summary: "A web tool that helps WhatsApp users create profile pictures with 'Also on Signal' badges, supporting the transition from WhatsApp to Signal.",
    image: '/images/badge.svg',
    width: 400,
    height: 330,
    imageAlt: 'A profile picture with a badge around its edge',
    href: 'https://signalbadge.eu/',
    stack: 'Built with plain HTML, CSS and JavaScript',
  },
  {
    slug: 'flightwatch',
    name: 'FlightWatch',
    summary: 'Golf tournament management system that allows multiple flights to track and view live scores, creating a more engaging tournament experience.',
    image: '/images/golf.svg',
    width: 400,
    height: 330,
    imageAlt: 'A golf flag on a hill',
    href: 'https://flightwatch.talboom.eu',
    stack: 'Built with MongoDB, Express, React and Node.js',
  },
  {
    slug: 'sidor',
    name: 'Sidor',
    summary: 'A minimalist todo application built with the MERN stack, focusing on clean design and intuitive user experience.',
    image: '/images/list.svg',
    width: 400,
    height: 330,
    imageAlt: 'A checklist',
    href: 'https://sidor.talboom.eu',
    stack: 'Built with MongoDB, Express, React and Node.js',
  },
];
