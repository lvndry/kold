
const social = [
  {
    name: "Email",
    icon: "email",
    link: `mailto:lvndry@proton.me`,
  },
];

const home = {
  path: "/",
  image: "/images/og/home.jpg",
  label: "Home",
  title: `Kold`,
  description: `Cold messaging on Linkedin made easy`,
  headline: <>Cold messaging on Linkedin made easy</>,
  featured: {
    display: true,
    title: <>Recent project: <strong className="ml-4">Once UI</strong></>,
    href: "/work/building-once-ui-a-customizable-design-system",
  },
  subline: (
    <>
      Send cold messages to your target audience with ease.
    </>
  ),
};

const about = {
  path: "/about",
  label: "About",
  title: "Why Kold Exists",
  description: `The story behind Kold and how cold messaging changed everything`,
  tableOfContent: {
    display: true,
    subItems: false,
  },
  avatar: {
    display: true,
  },
  calendar: {
    display: true,
    link: "https://cal.com",
  },
    intro: {
    display: true,
    title: "The Market Reality",
    description: (
      <>
        The job market has fundamentally changed. Applying to hundreds of job postings often results in single-digit response rates.
        Meanwhile, studies show you're 10x more likely to get hired when you have a referral. The problem? Most people don't know
        the right people. The solution? Start building relationships through cold messaging.
      </>
    ),
  },
    work: {
    display: true,
    title: "Who Needs Cold Messaging?",
    experiences: [
      {
        company: "Job Seekers",
        timeframe: "Stand out from the crowd",
        role: "10x Higher Success Rate",
        achievements: [
          <>
            Referred candidates are 10x more likely to get hired than those who apply through job boards.
          </>,
          <>
            Over 70% of jobs are filled through networking, not public postings.
          </>,
          <>
            Cold messaging is the first step to building the relationships that lead to referrals.
          </>,
        ],
        images: [],
      },
      {
        company: "Recruiters",
        timeframe: "Cut through the noise",
        role: "85% Higher Response Rate",
        achievements: [
          <>
            Generic outreach gets 3-5% response rates, while personalized messages get 85%+.
          </>,
          <>
            Top candidates get approached daily - your message needs to be exceptional.
          </>,
          <>
            Access tone-adaptive, role-specific messaging that aligns with your brand.
          </>,
        ],
        images: [],
      },
      {
        company: "Founders",
        timeframe: "Make every message count",
        role: "3x Better ROI",
        achievements: [
          <>
            You only get one chance to impress potential clients, partners, or investors.
          </>,
          <>
            Personalized business outreach gets 60% higher response rates than generic pitches.
          </>,
          <>
            Cold messaging delivers 3x better return on networking investment.
          </>,
        ],
        images: [],
      },
    ],
  },
  studies: {
    display: true,
    title: "The Solution for Each Audience",
    institutions: [
      {
        name: "For Job Seekers",
        description: <>AI analyzes hiring managers' profiles to create messages that highlight relevant experience and mutual connections.</>,
      },
      {
        name: "For Recruiters",
        description: <>Generate personalized outreach that references candidates' specific achievements and career goals.</>,
      },
      {
        name: "For Founders",
        description: <>Create compelling business proposals that demonstrate understanding of the recipient's challenges and opportunities.</>,
      },
    ],
  },
  technical: {
    display: true,
    title: "How Kold Helps",
    skills: [
      {
        title: "Profile Analysis",
        description: <>Our AI analyzes LinkedIn profiles to understand the recipient's background, interests, and recent activity.</>,
        images: [],
      },
      {
        title: "Personalized Messages",
        description: <>Generate unique, compelling messages that reference specific details from the recipient's profile and experience.</>,
        images: [],
      },
      {
        title: "Proven Templates",
        description: <>Built on successful cold messaging strategies that have helped thousands of people build meaningful professional relationships.</>,
        images: [],
      },
    ],
  },
};

const blog = {
  path: "/blog",
  label: "Blog",
  title: "Writing about design and tech...",
  description: `Read what Kold has been up to recently`,
  // Create new blog posts by adding a new .mdx file to app/blog/posts
  // All posts will be listed on the /blog route
};

const work = {
  path: "/work",
  label: "Work",
  title: `Projects – Kold`,
  description: `Design and dev projects by Kold`,
  // Create new project pages by adding a new .mdx file to app/blog/posts
  // All projects will be listed on the /home and /work routes
};

const gallery = {
  path: "/gallery",
  label: "Gallery",
  title: `Photo gallery – Kold`,
  description: `A photo collection by Kold`,
  // Images by https://lorant.one
  // These are placeholder images, replace with your own
  images: [
    {
      src: "/images/gallery/horizontal-1.jpg",
      alt: "image",
      orientation: "horizontal",
    },
    {
      src: "/images/gallery/horizontal-2.jpg",
      alt: "image",
      orientation: "horizontal",
    },
    {
      src: "/images/gallery/horizontal-3.jpg",
      alt: "image",
      orientation: "horizontal",
    },
    {
      src: "/images/gallery/horizontal-4.jpg",
      alt: "image",
      orientation: "horizontal",
    },
    {
      src: "/images/gallery/vertical-1.jpg",
      alt: "image",
      orientation: "vertical",
    },
    {
      src: "/images/gallery/vertical-2.jpg",
      alt: "image",
      orientation: "vertical",
    },
    {
      src: "/images/gallery/vertical-3.jpg",
      alt: "image",
      orientation: "vertical",
    },
    {
      src: "/images/gallery/vertical-4.jpg",
      alt: "image",
      orientation: "vertical",
    },
  ],
};

const generate = {
  path: "/generate",
  label: "Generate",
  title: "Generate Cold Messages",
  description: "Generate personalized cold messages for LinkedIn profiles",
};

export { about, blog, gallery, generate, home, social, work };

