// https://vitepress.dev/guide/custom-theme
import { h } from 'vue'
import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'
// @ts-expect-error
import './style.css'

// @ts-expect-error vitepress-plugin-sparql 0.3.5 ships no type declarations
import { SparqlForm } from "vitepress-plugin-sparql";

export default {
  extends: DefaultTheme,
  Layout: () => {
    return h(DefaultTheme.Layout, null, {
      // https://vitepress.dev/guide/extending-default-theme#layout-slots
    })
  },
  enhanceApp({ app, router, siteData }) {
    app.component('SparqlForm', SparqlForm);
  }
} satisfies Theme
