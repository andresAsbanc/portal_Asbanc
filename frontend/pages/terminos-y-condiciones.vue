<template>
  <div class="bg-white-border tyc-accordion">
      <div class="container" v-if="terms">
          <h1 class="title mt-0 pl-4 pr-4 pl-sm-1 pr-sm-1">{{ terms[0].name }}</h1>
        <div class="accordion container tyc-tab" :class="terms[0].term.length < 9 ? 'space-blank space-tyc':''" role="tablist">
            <b-card v-for="termino in terms[0].term" :key="termino.id" no-body class="mb-1 border-0 accordion-card">
                <b-card-header header-tag="header" class="p-1" role="tab">
                    <b-button block v-b-toggle="`accordion-${termino.id}`" class="accordion-btn no-border-btn ml-sm-3 pl-sm-5 pr-sm-5"> {{termino.my_order}}. {{termino.name}}</b-button>
                </b-card-header>
                <b-collapse :id="`accordion-${termino.id}`" role="tabpanel">
                    <b-card-body>                            
                        <b-card-text class="pl-sm-5" v-html="termino.content"></b-card-text>
                    </b-card-body>
                </b-collapse>
            </b-card>
        </div>                                                                                            
      </div>
      <div v-else>
          <p>No hay términos y condiciones..</p>
      </div>
	  <whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
  </div>
</template>

<script>
import Whatsapp from '~/components/Globals/whatsapp.vue'
export default {
	components:{
		Whatsapp
    },
    data(){
        return{
            terms: [],        
        }
    },
    head() {            
      if(this.seo[0]){
            return {
            title: this.seo[0].seo_title,
            meta: [
            { charset: 'utf-8' },
            { name: 'viewport', content: 'width=device-width, initial-scale=1' },
            {
                hid: 'description',
                name: 'description',
                content: this.seo[0].seo_description
            },
            {
                hid: 'keywords',
                name: 'keywords',
                content: this.seo[0].seo_keyword
            },
            { hid: 'og:image', name: 'og:image', content: this.seo[0].seo_image }
            ],       
        }
      }
    },
    async asyncData({ $axios }) {     
        const seos = await $axios.$get(`/seo/`)
        const seo  = seos.filter((seo) => seo.origin == 'TERMS')             
        const terms = await $axios.$get(`/term-condition/`)             
        const otherPages = await $axios.$get(`/other-pages/`)   
        return { terms,otherPages, seo }
    },
}
</script>

<style lang="scss">
.no-border-btn{
    border-bottom:0!important;
}
.faq-tabs{
    .tabs-asociacion{
        &:after{
            content: '';
            background: white;
            width: 100%;
            height: 4px;
            display: block;
            position: relative;
            top: -10px;
        }
    }
}

</style>