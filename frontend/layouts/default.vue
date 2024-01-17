<template>
  <div>
    <navb></navb>
    <template v-if="$vssWidth >= 768" >
      <Nuxt class="nuxt-body" v-if="!$store.state.isOpenSearch" />
      <searchbox v-else />
    </template>
    <template v-else>
      <Nuxt class="nuxt-body"  v-if="!$store.state.isOpenSearch" />
      <searchbox v-if="$store.state.isOpenSearch" />
    </template>
    <client-only>
      <cookie-law class="cookie-asbanc"  transitionName="slideFromBottom" buttonText="Aceptar Cookies">        
        <div class="Cookie__content" slot-scope="props">
          <div>
            <b>Cookies en este sitio</b>                    
            <p>
              {{$store.state.cookieMsg}} 
            </p>
          </div>
          <button class="Cookie__button" @click="props.accept"><span>Aceptar Cookies</span></button>
          <button class="exit-cookie" @click="props.close"><span>X</span></button>
        </div>       
      </cookie-law>
    </client-only>
    <foot></foot>
  </div>
</template>
<script>
import navb from '@/components/Globals/Navbar'
import searchbox from '@/components/Globals/searchBox'
import Foot from '~/components/Globals/FooterPage.vue'
import NuxtSSRScreenSize from 'nuxt-ssr-screen-size' 
export default {
  mixins: [NuxtSSRScreenSize.NuxtSSRScreenSizeMixin],
  components:{
    navb,
    Foot,
    searchbox    
  },
  render: {
    csp: {
      hashAlgorithm: 'sha256',
      policies: {
        'default-src': ["'self'"],      
        'report-uri': ['https://report.example.com/report-csp-violations'],
        'script-src': [
          "'self'",
          "'unsafe-inline'"
        ],
      },
      addMeta: true
    }
  },
  head() {    
      return {
        title: 'Asbanc',
        meta: [
          { charset: 'utf-8' },
          { name: 'viewport', content: 'width=device-width, initial-scale=1' },
          {
            hid: 'description',
            name: 'description',
            content: 'Asbanc'
          },
          { hid: 'og:image', name: 'og:image', content: '/images/seo_image.jpg' }
        ],       
    }
  },
  methods:{
    showSearch(){
        if(this.$vssWidth >= 768){
          return this.$store.state.isOpenSearch
        }
    }
  },
  mounted(){    
    this.$store.dispatch('getGeneralSeo')    
    this.$store.dispatch('getCookieText')
    

 
    var filetypes = /\.(zip|exe|dmg|pdf|doc.*|xls.*|ppt.*|ppsx|mp3|txt|rar|wma|mov|avi|wmv|flv|wav)$/i;
    var baseHref = '';
    // if (jQuery('base').attr('href') != undefined) baseHref = jQuery('base').attr('href');
    var hrefRedirect = '';
    
        // This will run when the .click-me element is clicked        
    document.getElementsByTagName('a').onclick = function(event) {
        var el = event.target;
        var track = true;
        var gaHitCallbackHandler = function() {
            window.location.href = hrefRedirect;
        }
        var href = (typeof(el.attr('href')) != 'undefined') ? el.attr('href') : '';
        var isThisDomain = href.match(document.domain.split('.').reverse()[1] + '.' + document.domain.split('.').reverse()[0]);
        if (!href.match(/^javascript:/i)) {
            var elEv = [];
            elEv.value = 0, elEv.non_i = false;
            if (href.match(/^mailto\:/i)) {
                elEv.category = 'email';
                elEv.action = 'click';
                elEv.label = href.replace(/^mailto\:/i, '');
                elEv.loc = href;
            } else if (href.match(filetypes)) {
                var extension = (/[.]/.exec(href)) ? /[^.]+$/.exec(href) : undefined;
                elEv.category = 'download';
                elEv.action = 'click-' + extension[0];
                elEv.label = href.replace(/ /g, '-');
                elEv.loc = baseHref + href;
            } else if (href.match(/^https?\:/i) && !isThisDomain) {
                elEv.category = 'external';
                elEv.action = 'click';
                elEv.label = href.replace(/^https?\:\/\//i, '');
                elEv.non_i = true;
                elEv.loc = href;
            } else if (href.match(/^tel\:/i)) {
                elEv.category = 'telephone';
                elEv.action = 'click';
                elEv.label = href.replace(/^tel\:/i, '');
                elEv.loc = href;
            } else track = false;

            if (track) {
                var ret = true;

                if ((elEv.category == 'external' || elEv.category == 'download') && (el.attributes('target') == undefined || el.attributes('target').toLowerCase() != '_blank')) {
                    hrefRedirect = elEv.loc;

                    ga('send', 'event', elEv.category.toLowerCase(), elEv.action.toLowerCase(), elEv.label.toLowerCase(), elEv.value, {
                        'nonInteraction': elEv.non_i,
                        'hitCallback': gaHitCallbackHandler
                    });

                    ret = false;
                } else {
                    ga('send', 'event', elEv.category.toLowerCase(), elEv.action.toLowerCase(), elEv.label.toLowerCase(), elEv.value, {
                        'nonInteraction': elEv.non_i
                    });
                }

                return ret;
            }
        }
    };

   

  }
}
</script>
<style>
html {
  font-family:
    'Source Sans Pro',
    -apple-system,
    BlinkMacSystemFont,
    'Segoe UI',
    Roboto,
    'Helvetica Neue',
    Arial,
    sans-serif;
  font-size: 16px;
  word-spacing: 1px;
  -ms-text-size-adjust: 100%;
  -webkit-text-size-adjust: 100%;
  -moz-osx-font-smoothing: grayscale;
  -webkit-font-smoothing: antialiased;
  box-sizing: border-box;
}

*,
*::before,
*::after {
  box-sizing: border-box;
  margin: 0;
}

.button--green {
  display: inline-block;
  border-radius: 4px;
  border: 1px solid #3b8070;
  color: #3b8070;
  text-decoration: none;
  padding: 10px 30px;
}

.button--green:hover {
  color: #fff;
  background-color: #3b8070;
}

.button--grey {
  display: inline-block;
  border-radius: 4px;
  border: 1px solid #35495e;
  color: #35495e;
  text-decoration: none;
  padding: 10px 30px;
  margin-left: 15px;
}

.button--grey:hover {
  color: #fff;
  background-color: #35495e;
}
</style>
