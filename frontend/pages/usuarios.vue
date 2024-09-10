<template>
    <div>      
        <h1 class="title pt-4 pt-sm-2 pt-lg-5 mt-2 mt-sm-0">
            {{seo[0].seo_title}}
        </h1>                    
        <div class="bg-gray">
                <div class="container">                
                    <div class="d-flex justify-content-center title-section">
                          <h1 class="title w-100 d-block">
                            Lo más relevante
                    </h1>                                
                    <div class="filter bank-filter align-self-center align-self-sm-end text-center">
                          <b-button v-b-toggle.temas-1 variant="link">Temas<b-icon icon="chevron-down" aria-hidden="true"></b-icon></b-button>
                        <b-collapse id="temas-1" class="mt-2 dropdown-radius dropdown-theme" v-if="themes.length">
                            <b-card v-for="theme in themes" :key="theme.id">                            
                                <template v-if="theme.sub_theme.length > 0">
                                    <b-button v-b-toggle="`collapse-${theme.id}-inner`" size="sm" :class="theme.sub_theme.length < 1 ? 'no-subtheme':''">{{ theme.title }}</b-button>
                                </template>
                                <template v-else>
                                    <b-button @click.prevent="selectTheme(theme.id,theme.title)" :class="filterTextTheme == theme.title ? 't-barlow-bold':''" size="sm" class="no-subtheme">{{ theme.title }}</b-button>
                                </template>
                                <b-collapse :id="`collapse-${theme.id}-inner`" class="mt-2">
                                    <b-card class="subthemecard" @click.prevent="selectSub(sub.id,sub.title,theme.id)" :class="filterTextTheme == sub.title ? 't-barlow-bold':''"  v-for="sub in theme.sub_theme" :key="sub.id">{{ sub.title }}</b-card>
                                </b-collapse>
                            </b-card>                         
                        </b-collapse>                        
                    </div>
                    </div>
                    <b-card-group class="banked-clients" v-if="bankedRelevant.length" deck>
                        <b-card class="card-styling relevant" v-for="(bank,index) in bankedRelevant" v-show="index <= 1" :key="bank.id" :style="`order:${bank.relevant}`">
                            <div class="hardcode-img-card">                                                        
                                <div  v-if="bank.type == 'IMAGE'" class="img-card" :style="`background-image:url(${bank.file})`"></div>
                                <video-player class="videoCard" v-else-if="bank.type == 'VIDEO'" :srcVideo="bank.file"></video-player>
                                <iframe controls="0" v-else-if="bank.type == 'URL'" class="videoCard" width="420" height="250"
                                :src="bank.url+'?controls=0&showinfo=1&rel=0&modestbranding=0'">
                                </iframe>
                                
                                <img v-else src="/images/img_card.jpg" alt="img">
                            </div>
                            <h3>{{bank.title | truncate(100)}}</h3>
                            <b-card-text>
                            {{ bank.text | truncate(100) }}
                            </b-card-text>
                            <a :href="'/usuario/'+bank.seo_url" class="btn btn-global btn-blank-pink">Ver más</a>
                        </b-card>                        
                          
                    </b-card-group>
                    <div class="container" v-else>
                        <h4 class="text-center t-blue">No hay información relevante sobre {{filterTextTheme}}...</h4>
                    </div>
                </div>
        </div>
        <div class="bg-yellow-bancarizados pt-lg-5" style="background-image:url('/images/abstract-logo-bg.svg')">
                <div class="container pt-lg-0">
                    <h1 class="title">
                        Más temas de interés
                    </h1>
                    <CardsBox v-if="banked.length" :date="false" urlIntern="usuario" :loadMoreData="true" :subtheme="filtersubtheme.toString()"  :limitCard="maxShow" :datas="banked"  class="mb-5 pl-4 pr-4 bank-cards" btnStyle="blank-pink" btnText="Ver más" @showMore="showMoreCard"  globalBtnStyle="pink" :globalBtnText="BtnCardText" />                    
                    <h4 v-else class="text-center t-blue">No hay información sobre {{filterTextTheme}}...</h4>
                </div>                
        </div>
		<whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
    </div>
</template>

<script>
import CardsBox from '@/components/Globals/CardsBox'
import videoPlayer from '@/components/Globals/VideoPlayer'
import Whatsapp from '~/components/Globals/whatsapp.vue'
export default {
    components:{
        CardsBox,
        videoPlayer,
		Whatsapp
    },
    data(){
        return{
            relevant:false,
            filtertheme:'',
            filtersubtheme:'',
            filterTextTheme:'Temas',
            themes:[],
            banked:[],
            bankedRelevant:[],
            maxShow:3,
            totalShow:0,
            BtnCardText:'Ver más',
        }
    },
    head() {    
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
    },
    async asyncData({ $axios }) {
        const seos = await $axios.$get(`/seo/`)
        const seo  = seos.filter((seo) => seo.origin == 'USER')     
        const themes = await $axios.$get(`/banked/theme/`)     
        const banked = await $axios.$get(`/banked/tips/?end=2`)
        const bankedRelevant = await $axios.$get(`/banked/tips/?last=2`)   
        const otherPages = await $axios.$get(`/other-pages/`)  
    return { themes, banked, bankedRelevant, seo, otherPages }
    },
    mounted(){
        this.totalShow = this.banked.length        
    },
    filters:{
        truncate(value,length){
            length = length || 15;
            if (!value || typeof value !== "string") return "";
            if (value.length <= length) return value;
            return value.substring(0, length) + "...";
        }
    },
    methods:{
        async selectSub(id,name,idtheme){
             const subtheme = await this.$axios.$get(`/banked/tips/?end=2&theme=${idtheme}&sub_theme=${id}`)
             var subtheme_relevant = await this.$axios.$get(`/banked/tips/?last=2&theme=${idtheme}&sub_theme=${id}`)
            this.filtersubtheme = id
            this.filterTextTheme = name
            
            this.banked = subtheme
            this.bankedRelevant = subtheme_relevant
            this.$root.$emit('bv::toggle::collapse', 'temas-1')
        },
          async selectTheme(id,name){
             const theme = await this.$axios.$get(`/banked/tips/?end=2&theme=${id}`)
             var theme_relevant = await this.$axios.$get(`/banked/tips/?last=2&theme=${id}`)                          
            this.filtertheme = id
            this.filterTextTheme = name
            this.banked = theme

            this.bankedRelevant = theme_relevant
            this.$root.$emit('bv::toggle::collapse', 'temas-1')
        },
        showMoreCard(){            
            var currentLength = this.banked.length
            var compare = currentLength - 3
            if(Math.sign(compare) == -1){
                console.log('es negativo')
            }else{
                if(compare.length >= 3){                    
                    this.maxShow = this.maxShow + 3
                }else{
                    this.maxShow = this.maxShow + compare   
                    this.BtnCardText = ''                 
                }
            }
        }   
    }
}
</script>

<style lang="scss">
.ytp-chrome-top{
    display: none!important;
}

</style>