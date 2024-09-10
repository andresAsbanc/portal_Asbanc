<template>
  <div class="bg-white-border">
    
        <div class="container faq-tabs">
        <h1 class="title mt-0">{{ faqs[0].name}}</h1>  
        <div class="dropdown-zone">
            <b-dropdown id="dropdown-asosiacion" :text="faqCategories[tabIndex]" class="d-block d-md-none mx-auto with-line">
                <b-dropdown-item v-for="(tab,index) in faqCategories" :class="faqCategories[tabIndex] == tab ? 'selected':''" @click="groupNameTab(tab); tabIndex = index"  :key="index" >{{tab}}</b-dropdown-item>              
            </b-dropdown>
        </div> 
        <client-only>
            <b-tabs content-class="mt-md-4 mb-5 pt-lg-4 tab-global" v-model="tabIndex" justified>                    
                <b-tab class="tabs-asociacion" v-for="(tab,index) in faqCategories" :key="index" @click.prevent="groupNameTab(tab)" :title="tab" :class="presentFaqs <  5 ? 'space-blank':''">                
                    <div class="accordion pl-0 pr-0 container"  role="tablist">
                        <b-card v-for="faq in faqs[0].questions" :key="faq.id" no-body v-show="faq.group.name == tab" class="mb-1 border-0 accordion-card">
                            <b-card-header header-tag="header" class="p-1" role="tab">
                                <b-button block v-b-toggle="`accordion-${faq.id}`" class="accordion-btn faq-btn pb-4 pt-3 pr-sm-4">{{faq.question}}</b-button>
                            </b-card-header>
                            <b-collapse :id="`accordion-${faq.id}`"  role="tabpanel">
                                <b-card-body class="pl-1">                            
                                    <b-card-text v-html="faq.answer"></b-card-text>
                                </b-card-body>
                            </b-collapse>
                        </b-card>
                    </div>                                                                                            
                </b-tab>
            </b-tabs>
        </client-only>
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
            tabIndex:0,
            presentFaqs:1,
            faqs: [
                {
                    id: 1,
                  question: "Lorem ipsum dolor sit amet?",
                  answer: "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Curabitur in nulla nec purus pharetra sollicitudin. Curabitur lacinia sagittis vulputate. Maecenas vehicula dolor in finibus congue. Sed ut augue non elit ultrices pulvinar at eget diam.",
                  my_order: 1,
                  webinar: 3
                },
                {
                  id: 2,
                  question: "te gusta esta prueba?",
                  answer: "Si",
                  my_order: 2,
                  webinar: 3
                },
                {
                id: 3,
                  question: "Lorem ipsum sit amet?",
                  answer: "Lorem  sit amet, consectetur adipiscing elit. Curabitur in nulla nec purus pharetra sollicitudin. Curabitur lacinia sagittis vulputate. Maecenas vehicula dolor in finibus congue. Sed ut augue non elit ultrices pulvinar at eget diam.",
                  my_order: 3,
                  webinar: 3
                },
            ],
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
        const seo  = seos.filter((seo) => seo.origin == 'FAQ')
        const type = await $axios.$get(`/type/`)             
        const faqs = await $axios.$get(`/faq/`)             
        const otherPages = await $axios.$get(`/other-pages/`)   
        return { type,faqs,otherPages, seo }
    },
    methods:{
        linkTab(idx) {
            if (this.tabIndex === idx) {
            return ['bg-primary', 'text-light']
            } else {
            return ['bg-light', 'text-info']
            }
        },
        groupNameTab(tab){                                 
            const presentInfo = this.faqs[0].questions.filter((faq) => 
                tab == faq.group.name
            );
            this.presentFaqs = presentInfo.length                        
        }
    },
    computed:{
        faqCategories(){
            var categories = this.otherPages[0].tagging.split('|')
            return categories;
        }
    }    
}
</script>

<style>

</style>