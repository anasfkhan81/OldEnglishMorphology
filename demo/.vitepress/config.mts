import { defineConfig } from 'vitepress'
// @ts-expect-error vitepress-plugin-sparql 0.3.5 ships no type declarations
import { SparqlPlugin } from 'vitepress-plugin-sparql'

// https://vitepress.dev/reference/site-config
export default defineConfig({
  title: "Modelling Old English Strong Verbs in OntoLex-Lemon",
  base: "/OldEnglishMorphology/",
  description: "A demo for the DH 2027 submission",
  themeConfig: {
    // https://vitepress.dev/reference/default-theme-config
    nav: [
      {text: 'Home', link: '/'},
      {text: 'Queries', link: '/queries'}
    ],

    sidebar: [
      {
        text: 'Queries',
        items: [
          {text: 'Class agreement', link: '/queries/class-agreement'},
          {text: 'Headword variation', link: '/queries/headword-variation'},
        ]
      }
    ],

    socialLinks: [
      {icon: 'github', link: 'https://github.com/anasfkhan81/OldEnglishMorphology'}
    ]
  },
  vite: {
    plugins: [SparqlPlugin()]
  }
})
