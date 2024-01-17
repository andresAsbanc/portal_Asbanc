require('dotenv').config()
//import { resolve } from 'path'
module.exports = {
  // Global page headers (https://go.nuxtjs.dev/config-head)
  telemetry:false,
  alias:{
    'images': './static/images',
  },
  head: {
    title: 'asbanc',
    meta: [
      { charset: 'utf-8' },
      { name: 'viewport', content: 'width=device-width, initial-scale=1' },
      { hid: 'description', name: 'description', content: '' }
    ],
    link: [
      { rel: 'icon', type: 'image/x-icon', href: '/favicon.ico' }
    ]
  },
  // Global CSS (https://go.nuxtjs.dev/config-css)
  css: [
    '@/assets/css/main.scss',
    'video.js/dist/video-js.css'
  ],
  // Plugins to run before rendering page (https://go.nuxtjs.dev/config-plugins)
  plugins: [
    { src: '@/plugins/nuxt-swiper-plugin.js', mode: 'client' },
    { src: '@/plugins/vue-slick-carousel.js' },
    { src: '@/plugins/nuxt-video-player-plugin.js', ssr: false },
    { src: '@/plugins/axios.js' },
    { src: '@/plugins/vee-validate.js' },
    {src: '@/plugins/vue-cookie-law.js', mode: 'client'}
  ],

  // Auto import components (https://go.nuxtjs.dev/config-components)
  components: true,

  // Modules for dev and build (recommended) (https://go.nuxtjs.dev/config-modules)
  buildModules: [
    // other build modules
    '@nuxtjs/moment',
    '@nuxtjs/google-analytics'
  ],
  googleAnalytics: {
    id: 'UA-60204617-1'
  },
  moment: {
    defaultLocale: 'es',
    locales: ['es']
  },
  // Modules (https://go.nuxtjs.dev/config-modules)
  modules: [
    // https://go.nuxtjs.dev/bootstrap
    'bootstrap-vue/nuxt',
    // https://go.nuxtjs.dev/axios
    '@nuxtjs/axios',        
    '@nuxtjs/dotenv',
    '@nuxtjs/sitemap',
    'nuxt-robots-module',
    'vue-social-sharing/nuxt',
    '@nuxtjs/recaptcha',
    '@nuxtjs/gtm',
    ['nuxt-facebook-pixel-module', {
      /* module options */
      track: 'PageView',
      pixelId: '194071835926244',
      autoPageView: true,
      disabled: false
    }],
  ],
  gtm: {
    id: 'GTM-NSZVWLQ'
  },
  recaptcha: {
    hideBadge: false,
    siteKey: '6LcV1hkaAAAAAJCbKAWGCl8sG5vzk-WKF7O9opEL',
    version: 2,
    size: 'normal' // Size: 'compact', 'normal', 'invisible' 
  },
  bootstrapVue: {
    icons: true
  },
  sitemap: {
    hostname: 'https://asbanc.com.pe',
    gzip: true,
    exclude: [
      '/admin/**'
    ]
  },
  router: {    
    extendRoutes(routes, resolve) {
      routes.push({
        name: 'custom',
        path: '*',
        component: resolve(__dirname, 'pages/404.vue')
      })
    }
  },
  babel: { compact: true },
  env: {
    baseUrl: process.env.BASE_URL || 'http://localhost:3000',
    backUrl: process.env.BACK_URL
  },
  axios: {
    // See https://github.com/nuxt-community/axios-module#options
    baseURL: process.env.SERVER,
    proxyHeaders: false,
    credentials: false,
    https:false
  },
  // Build Configuration (https://go.nuxtjs.dev/config-build)
  build: {
    transpile: ["vee-validate/dist/rules"],
  },
  proxy: {
    '/api/': { target: process.env.BACK_URL, pathRewrite: {'^/api/': ''}, changeOrigin: true }
  }
}
