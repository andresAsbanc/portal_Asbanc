<template>
  <div class="pt-5 ">          
    <div class="bg-white-rounded">
          <div class="container mb-5 mb-sm-1">
            <h1 class="title pt-4 pt-sm-1 pt-lg-4 mt-2 mt-sm-0">
                {{seo[0].seo_title}}
            </h1>  
        
        <div class="dropdown-zone stadistic-zone" v-if="reportBank && trimesterReport && tamborList">
            <b-dropdown id="dropdown-asosiacion" :text="tabIndex == 0 ? 'Informe Bancario': tabIndex == 1 ? trimesterReport.seo_title:'Tasa limabor'" class="selector-mobile mx-auto with-line">
                <b-dropdown-item v-show="tabIndex != 0" @click="tabIndex = 0">Informe Bancario</b-dropdown-item>
                <b-dropdown-item :class="tabIndex == 2 ? 'border-bottom-0':''" v-show="tabIndex != 1" @click="tabIndex = 1">{{trimesterReport.seo_title}} </b-dropdown-item>
                <b-dropdown-item v-show="tabIndex != 2" @click="tabIndex = 2">Tasa limabor</b-dropdown-item>            
            </b-dropdown>
        </div>

        <b-tabs content-class="mt-sm-2 mt-lg-1 mb-1 pt-lg-3 tab-global"  v-model="tabIndex" justified>            
            <b-tab class="tabs-asociacion" @click="closeDropdown" v-for="tab in tabInfo" :key="tab.id" :title="tab.title">
                  <client-only>
                        <div class="container">           
                        <p class="text-center text-md-left t-blue pl-sm-5 pr-sm-5 weight-bold" v-if="tab.id == 2 && trimesterReport != null" v-html="trimesterReport.text"></p>             
                    </div>                                                                        

                    <div class="container pb-1">
                        <div class="w-100 d-flex justify-content-end year-trimestral" v-if="tab.id == 2">
                            <div class="filter-year align-self-center align-self-sm-end text-center p-sm-4 pr-sm-5" >
                                <b-button v-b-toggle.year-1 ref="yearTrim" variant="link">{{yearTri}} <img src="/images/chevron-blue.png" alt=""></b-button>
                                <b-collapse id="year-1" class="mt-2">
                                    <b-card v-for="(year,index) in yearList" :key="index">                            
                                        <b-button :class="year == yearTri ? 't-barlow-bold':''" @click.prevent="selectYear(year)" size="sm">{{ year }}</b-button>                                      
                                    </b-card>                                                                               
                                </b-collapse>
                            </div>
                        </div>                                             
                        <p class="text-center text-md-left t-blue pl-sm-5 pr-sm-4 mb-0 weight-bold" v-if="tab.id == 1" v-html="bankInformationText"></p>    
                         <div class="w-100 d-flex justify-content-center justify-content-sm-end" v-if="tab.id == 1">
                            <div class="filter-year align-self-center align-self-sm-end text-center p-sm-2 pr-sm-2" v-if="tab.id == 1">
                                <b-button @click.prevent="closeSide('year')" ref="yearB" v-b-toggle.year-2 variant="link">{{yearBank}} <img src="/images/chevron-blue.png" alt=""></b-button>
                                <b-collapse id="year-2" class="p-0 m-0">
                                    <b-card v-for="(year,index) in yearListBank" :key="index">                            
                                        <b-button :class="year == yearBank ? 't-barlow-bold':''" @click.prevent="selectYearBank(year)" size="sm">{{ year }}</b-button>                                      
                                    </b-card>                                                                               
                                </b-collapse>
                            </div>
                            <div class="filter-year filter-month align-self-center align-self-sm-end text-center p-sm-2 pr-sm-4" v-if="tab.id == 1">
                                <b-button @click.prevent="closeSide('month')" ref="monthB" v-b-toggle.month-1 variant="link">{{ $store.state.monthNames[MonthBank] }} <img src="/images/chevron-blue.png" alt=""></b-button>
                                <b-collapse id="month-1" class="p-0 m-0">
                                    <b-card :style="`order:${month}`" v-for="(month,index) in monthListBank" :key="index">                            
                                        <b-button  @click.prevent="selectMonthBank(month)" :class="month == MonthBank ? 't-barlow-bold':''" class="text-capitalize" size="sm">{{ $store.state.monthNames[month] }}</b-button>                                      
                                    </b-card>                                                                               
                                </b-collapse>
                            </div>
                        </div>                  
                        <h4 class="t-blue text-center p-4" v-show="stadistics.length == 0 && tab.id == 1">No hay informes disponibles</h4>                           
                        <CardBox :datas="stadistics"  :monthSelected="MonthBankSelected" :yearSelected="yearBankSelected" urlIntern="estadistica-del-sector" v-if="tab.id == 1" :loadMoreData="true" :limitCard="maxShow" :bankreport="true" :subtheme="filtersubtheme.toString()" class="pl-1 pr-0 pl-sm-4 pr-sm-4 pl-md-5 pr-md-5 pl-lg-4 pr-lg-4 pb-lg-4" btnStyle="blank-pink" btnText="Ver más" @showMore="showMoreCard"  globalBtnStyle="pink" :globalBtnText="BtnCardText" />
                        <div v-else-if="tab.id == 2" class="row mx-auto d-flex justify-content-center">                            
                            <template v-if="trimesterReport.list_reports != undefined">
                                
                                <div class="notify-box mt-4 col-sm-5 col-12 yellow-content tiny ml-sm-3 mr-sm-3" v-for="report in trimesterListReport" :key="report.id"  style="background-image:url('/images/abstract-logo-bg.svg')">
                                    <div class="container text-center">                                    
                                        <h3> {{report.title}}</h3>
                                        <p>Trimestre: {{report.trimester}} - {{ report.year }}</p>
                                        <a :href="report.file_evolution" class="text-center p-3 pt-4" @click.prevent="downloadImage(report.file_evolution,report.title+'.pdf')">Descargar <b-icon icon="download" aria-hidden="true"></b-icon></a>
                                    </div>
                                </div>
                            </template>
                            <template v-else>
                                <p>No hay reportes trimestrales cargados.</p>
                            </template>
                        </div>

                        <div v-else>
                            <div class="row mx-auto d-flex justify-content-center" v-if="tamborList">
                                <p class="text-center text-md-left t-blue pl-sm-5 pr-sm-5 pb-3 weight-bold w-100" v-if="tamborList[0].text" v-html="tamborList[0].text"></p>
                                <div class="notify-box col-lg-5 col-12 blue-content tiny ml-sm-3 mr-sm-3" v-for="tambor in tamborList" :key="tambor.id"  style="background-image:url('/images/abstract-logo-bg.svg')">                                    
                                    <div class="container text-center">                                                                            
                                        <h3 class="pb-4">{{tambor.title_limabor}}</h3>                                        
                                        <a v-if="tambor.file_limabor" :href="tambor.file_limabor" class="text-center p-3 pt-4" @click.prevent="downloadImage(tambor.file_limabor,tambor.title_limabor+WhatExtention(tambor.file_limabor))">Descargar <b-icon class="ml-2" icon="download" aria-hidden="true"></b-icon></a>
                                    </div>
                                </div>
                                <div class="notify-box col-lg-5 col-12 blue-content tiny ml-sm-3 mr-sm-3" v-for="tambor in tamborList" :key="tambor.id"  style="background-image:url('/images/abstract-logo-bg.svg')">                                    
                                    <div class="container text-center">                                                                            
                                        <h3 class="pb-4">{{tambor.title_evolution}}</h3>                                        
                                        <a v-if="tambor.file_evolution" :href="tambor.file_evolution" class="text-center p-3 pt-4" @click.prevent="downloadImage(tambor.file_evolution,tambor.title_limabor_fifth+WhatExtention(tambor.file_evolution))">Descargar <b-icon class="ml-2" icon="download" aria-hidden="true"></b-icon></a>
                                    </div>
                                </div>
                                <!--two, three, four and five -->
                                <div v-if="tambor.title_limabor_second" class="mt-lg-4 notify-box col-lg-5 col-12 blue-content tiny ml-sm-3 mr-sm-3" v-for="tambor in tamborList" :key="tambor.id"  style="background-image:url('/images/abstract-logo-bg.svg')">                                    
                                    <div class="container text-center">                                                                            
                                        <h3 class="pb-4">{{tambor.title_limabor_second}}</h3>                                        
                                        <a v-if="tambor.file_limabor_second" :href="tambor.file_limabor_second" class="text-center p-3 pt-4" @click.prevent="downloadImage(tambor.file_limabor_second,tambor.title_limabor_second+WhatExtention(tambor.file_limabor_second))">Descargar <b-icon class="ml-2" icon="download" aria-hidden="true"></b-icon></a>
                                    </div>
                                </div>
                                <div v-if="tambor.title_limabor_third" class="mt-lg-4 notify-box col-lg-5 col-12 blue-content tiny ml-sm-3 mr-sm-3" v-for="tambor in tamborList" :key="tambor.id"  style="background-image:url('/images/abstract-logo-bg.svg')">                                    
                                    <div class="container text-center">                                                                            
                                        <h3 class="pb-4">{{tambor.title_limabor_third}}</h3>                                        
                                        <a v-if="tambor.file_limabor_third" :href="tambor.file_limabor_third" class="text-center p-3 pt-4" @click.prevent="downloadImage(tambor.file_limabor_third,tambor.title_limabor_third+WhatExtention(tambor.file_limabor_third))">Descargar <b-icon class="ml-2" icon="download" aria-hidden="true"></b-icon></a>
                                    </div>
                                </div>
                                <div v-if="tambor.title_limabor_fourth" class="notify-box mt-lg-4 col-lg-5 col-12 blue-content tiny ml-sm-3 mr-sm-3" v-for="tambor in tamborList" :key="tambor.id"  style="background-image:url('/images/abstract-logo-bg.svg')">                                    
                                    <div class="container text-center">                                                                            
                                        <h3 class="pb-4">{{tambor.title_limabor_fourth}}</h3>                                        
                                        <a v-if="tambor.file_limabor_fourth" :href="tambor.file_limabor_fourth" class="text-center p-3 pt-4" @click.prevent="downloadImage(tambor.file_limabor_fourth,tambor.title_limabor_fourth+WhatExtention(tambor.file_limabor_fourth))">Descargar <b-icon class="ml-2" icon="download" aria-hidden="true"></b-icon></a>
                                    </div>
                                </div>
                                <div v-if="tambor.title_limabor_fifth" class="notify-box mt-lg-4 col-lg-5 col-12 blue-content tiny ml-sm-3 mr-sm-3" v-for="tambor in tamborList" :key="tambor.id"  style="background-image:url('/images/abstract-logo-bg.svg')">                                    
                                    <div class="container text-center">                                                                            
                                        <h3 class="pb-4">{{tambor.title_limabor_fifth}}</h3>                                        
                                        <a v-if="tambor.file_limabor_fifth" :href="tambor.file_limabor_fifth" class="text-center p-3 pt-4" @click.prevent="downloadImage(tambor.file_limabor_fifth,tambor.title_limabor_fifth+WhatExtention(tambor.file_limabor_fifth))">Descargar <b-icon class="ml-2" icon="download" aria-hidden="true"></b-icon></a>
                                    </div>
                                </div>
                                <div class="w-100 text-center mt-5">
                                    <p class="t-blue font-weight-bold">Actualizado al {{$moment(tamborList[0].updated_date).format('DD/MM/YYYY')}}</p>
                                </div>
                            </div>
                            <div v-else>
                                <p>No hay Tasa limabor cargados.</p>
                            </div>
                        </div>                      
                    </div> 
                </client-only>                         
            </b-tab>
        </b-tabs>
      </div>
    </div>
	<whatsapp v-if="otherPages[0].wsp_number && otherPages[0].show_wsp_number" :url="otherPages[0].wsp_number"></whatsapp>
  </div>


</template>

<script>
import CardBox from '~/components/Globals/CardBox.vue';
import Whatsapp from '~/components/Globals/whatsapp.vue'
import { saveAs } from 'file-saver';
var FileSaver = require('file-saver');
  export default {    
    components:{        
        CardBox,
		Whatsapp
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
    data(){
        return{
            tabIndex:0,
            maxShow:5,
            tabSelected:0,
            totalShow:0,
            filtersubtheme:'',
            stadistics:[],
            ifIOS:false,
            yearBank:'Año',
            yearBankSelected:0,
            MonthBank:'Mes',
            MonthBankSelected:0,
            yearTri:'Año',
            BtnCardText:'Ver más',
            tabInfo:[
                {   
                    id:1,
                    title:'Informe bancario'                   
                },
                {   
                    id:2,
                    title:'Informe trimestral'                 
                },
                {   
                    id:3,
                    title:'Tasa limabor'               
                }                        
            ],           
            reportBank:[],
            trimesterReport:[],
            tamborList:[],
            yearList:[],            
            yearListBank:[],    
            monthListBank:[],            
        }
    },
    async asyncData({ $axios }) {
        const seos = await $axios.$get(`/seo/`)
        const seo  = seos.filter((seo) => seo.origin == 'STADISTIC')     
        const report = await $axios.$get(`/banking-reports/`) 
        const otherPages = await $axios.$get(`/other-pages/`)
        const trimester = await $axios.$get(`/trimester-reports/`)    
        const trimesterListReport = await $axios.$get(`/trimester-list-reports/`)            
        const tambor = await $axios.$get(`/rate/`) 
        const bankInformationText = report[0].text
        const reportBank = report[0],
            trimesterReport = trimester[0],
            tamborList = tambor;                
                
        return { bankInformationText, reportBank,trimesterReport, trimesterListReport ,tamborList,seo, otherPages }
    },    
    methods:{           
        WhatExtention(file){
            return (file.includes('.pdf')) ? '.pdf':'.xlsx'             
        },
        closeDropdown(){            
            if(this.$refs.monthB[0].ariaExpanded == 'true'){                        
                this.$root.$emit('bv::toggle::collapse', 'month-1')
            }  
            if(this.$refs.yearB[0].ariaExpanded == 'true'){                        
                this.$root.$emit('bv::toggle::collapse', 'year-2')
            }
            if(this.$refs.yearTrim[0].ariaExpanded == 'true'){                        
                this.$root.$emit('bv::toggle::collapse', 'year-1')
            }  
        },
         closeSide(type){                        
            if(type == 'year'){                                        
                if(this.$refs.monthB[0].ariaExpanded == 'true'){                        
                    this.$root.$emit('bv::toggle::collapse', 'month-1')
                }                    
            }else{
                if(this.$refs.yearB[0].ariaExpanded == 'true'){                        
                    this.$root.$emit('bv::toggle::collapse', 'year-2')
                }                    
                
            }            
        },
        downloadImage(file,name){
            FileSaver.saveAs(file, name);                         
        }, 
        forceFileDownload(response, title) {            
            const url = window.URL.createObjectURL(new Blob([response.data]))
            const link = document.createElement('a')
            link.href = url
            link.setAttribute('download', title)
            document.body.appendChild(link)
            link.click()
        },
        downloadWithAxios(url, title) {
            this.$axios({
                method: 'get',
                url,
                responseType: 'arraybuffer',
            })
                .then((response) => {
                this.forceFileDownload(response, title)
                })
                .catch(() => console.log('error occured'))
        },   
        linkTab(idx) {
            if (this.tabIndex === idx) {
            return ['bg-primary', 'text-light']
            } else {
            return ['bg-light', 'text-info']
            }
        },
        preSelectSection(hash){
            if(hash.includes('informe-bancario')){
                this.tabIndex = 0
            }else if(hash.includes('informe-trimestral')){
                this.tabIndex = 1
            }else if(hash.includes('tasa-limabor')){
                this.tabIndex = 2
            }
        },
        filterYearAndMonths(){            
            for(var year in this.trimesterReport.list_reports){
                if(this.yearList.indexOf(this.trimesterListReport[year].year) === -1){
                    this.yearList.push(this.trimesterListReport[year].year)
                }
            }
            for(var year in this.reportBank.list_banking_reports){                
                if(this.yearListBank.indexOf(this.reportBank.list_banking_reports[year].register_date.split('-')[0]) === -1){
                    this.yearListBank.push(this.reportBank.list_banking_reports[year].register_date.split('-')[0])    
                }            
            }
            for(var month in this.reportBank.list_banking_reports){                
                if(this.monthListBank.indexOf(this.reportBank.list_banking_reports[month].register_date.split('-')[1]) === -1){
                    this.monthListBank.push(this.reportBank.list_banking_reports[month].register_date.split('-')[1])    
                }            
            }
            
            
        },               
        async selectYear(year){
            const yearSelect = await this.$axios.$get(`/trimester-list-reports/?year=${year}`)             
            this.trimesterListReport = yearSelect    
            this.yearTri = year        
            this.$root.$emit('bv::toggle::collapse', 'year-1')
        },
        async selectYearBank(year){            
            // const yearSelect = await this.$axios.$get(`/list-banking-reports/?year=${year}`)     
             if(this.MonthBankSelected == 0){
                var yearSelect = await this.$axios.$get(`/list-banking-reports/?year=${year}`)             
            }else{
                var yearSelect = await this.$axios.$get(`/list-banking-reports/?month=${this.MonthBankSelected}&year=${year}`)             
            }        
            this.reportBank = yearSelect     
            this.stadistics = yearSelect
            this.yearBankSelected = parseInt(year)
            this.yearBank = year
            this.$root.$emit('bv::toggle::collapse', 'year-2')
        },
        async selectMonthBank(month){                    
            if(this.yearBankSelected == 0){
                var monthSelect = await this.$axios.$get(`/list-banking-reports/?month=${month}`)             
            }else{
                var monthSelect = await this.$axios.$get(`/list-banking-reports/?month=${month}&year=${this.yearBankSelected}`)             
            }
            
            this.MonthBankSelected = parseInt(month)
            this.MonthBank = month
            this.stadistics = monthSelect
            this.$root.$emit('bv::toggle::collapse', 'month-1')
        },
        async selectMonthAndYearBank(month,year){                   
            const monthYearSelect = await this.$axios.$get(`/list-banking-reports/?month=${month}&year=${year}`)             
            this.reportBank = monthYearSelect      
            this.stadistics = monthYearSelect      
            this.$root.$emit('bv::toggle::collapse', 'year-2')
            this.$root.$emit('bv::toggle::collapse', 'month-1')
        },
        showMoreCard(){            
            var currentLength = this.tabInfo.length
            var compare = currentLength - 3
            if(Math.sign(compare) == -1){                
            }else{
                if(compare.length >= 3){                    
                    this.maxShow = this.maxShow + 3
                }else{
                    this.maxShow = this.maxShow + compare   
                    this.BtnCardText = ''                 
                }
            }
        } 
    },
    created(){        
        this.preSelectSection(this.$route.hash)        
        this.stadistics = this.reportBank.list_banking_reports                
    },
    mounted(){
        this.filterYearAndMonths()
        this.tabInfo[0].title = this.reportBank.seo_title
        this.tabInfo[1].title = this.trimesterReport.seo_title
        this.tabInfo[2].title = this.tamborList[0].seo_title
        if(this.yearList.length){
            this.selectYear(this.yearList[0])
            setTimeout(() => {
                this.$root.$emit('bv::toggle::collapse', 'year-1')
            }, 1);
        }
        this.ifIOS = (/iPad|iPhone|iPod/.test(navigator.platform) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1)) && !window.MSStream
    }    

}
</script>

<style>

</style>