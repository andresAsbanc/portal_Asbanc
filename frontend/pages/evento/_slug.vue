<template>
  <div>     
    <div v-if="event" class="event-intern pt-2 pt-md-0 pt-lg-4">
      <div class="breadcrump-base mb-0 mb-md-4 mb-lg-1 bg-white">
        <b-breadcrumb class="mt-sm-0 pb-0 mb-0 mb-md-4 mb-lg-1 container">
            <b-breadcrumb-item to="/">
            <b-icon icon="house-door" scale="1.25" shift-v="1.25" aria-hidden="true"></b-icon>            
            </b-breadcrumb-item>
            <b-breadcrumb-item to="/eventos">Eventos</b-breadcrumb-item>                        
            <b-breadcrumb-item active v-if="event">{{ event.seo_title}}</b-breadcrumb-item>
        </b-breadcrumb>
      </div>
      <social-float :url="baseUrl+'/evento/'+event.seo_url" :hashtags="event.seo_keyword" :titulo="event.title" class="mt-5 event-social"></social-float>
      <div class="container banner-gray text-center mb-4" :style="`background-image:url('${event.banner[0].image}')`">
          <p class="banner-text"  :style="`color:${event.banner[0].color_text}`"><span v-if="event.banner[0].text">{{event.banner[0].text}}</span> </p>
          <VueSlickCarousel class="slide-sponsor pt-4 ml-5 mr-5" :class="event.banner[0].text ? '':'mt-4'" v-bind="slickOptions">                            
              <div class="p-3" v-for="sponsor in event.sponsor[0].list" :key="sponsor.id">
                <div class="p-3 pl-4 pr-4 bg-white waveAb">
                  <a :href="sponsor.url" target="_blank"><img :src="sponsor.image" alt=""> </a>               
                </div>
              </div>
          </VueSlickCarousel>  
      </div>

        <div class="d-block d-lg-none">
          <div class="dropdown-zone mb-0" >
            <b-dropdown id="dropdown-asosiacion" :text="tabInfo[tabSelected].title" class="d-block  d-lg-none mx-auto with-line">
                <b-dropdown-item 
                  v-for="tab in tabInfo" 
                  :key="tab.id" 
                  :disabled="isTabDisabled(tab.id, event.final_date)"
                  @click="tabSelected = tab.id;goToNextEventMobile(tab.id)"
                >
                  {{tab.title}}
                </b-dropdown-item>              
            </b-dropdown>
          </div>
        </div>

          <b-tabs content-class="mb-5 pt-sm-2 tab-global" v-model="tabSelected" justified>
            <b-tab title="Información" active>
                <client-only>
                  <template v-if="event.information">
                  <div v-for="(information,index) in event.information" :key="index">
                  <div class="container">                                   
                      <h2 class="text-center title t-blue p-3">Descripción</h2>
                      <p class="text-center description-text t-blue pl-md-5 pr-md-5 ml-sm-5 mr-sm-5" v-html="information.description"></p>
                  </div>
                  <div v-if="daysLeft > 0" class="franja-yellow text-center">
                    <p class="t-blue">Faltan <b class="t-barlow-bold">{{daysLeft}} <span class="t-barlow-bold" v-if="daysLeft != 1">días</span><span class="t-barlow-bold" v-if="daysLeft == 1">día</span></b> para el inicio del evento</p>
                  </div>
                  <div class="container pt-3">                  
                      <h2 class="text-center title t-blue pb-0" v-if="event.information[0].tagging">Dirigido</h2>
                      <div class="dirigido" :class="event.institutional_support ? 'pb-0':'pb-3'">                          
                            <div v-for="(dirigido,index) in dirigidos" :key="dirigido" :class="index == dirigidos.length - 1 ? 'last-line':''" class="right-line col-sm-2 col-12 text-center t-blue d-block d-md-none">
                              <span>{{ dirigido }}</span>
                            </div>                          
                            <VueSlickCarousel :centerMode="dirigidos.length < 6 ? true:false" class="slick-dirigidos" v-bind="Slickdirigidos" >
                              <div v-for="dirigido in dirigidos" :key="dirigido" class="slick-box-dirigidos col-sm-2 col-12 text-center t-blue">
                                <span>{{ dirigido }}</span>
                              </div>                          
                            </VueSlickCarousel>   
                      </div>  
                  </div>
                  <div v-if="event.institutional_support" class="container mb-4 mb-sm-5 pl-5 pr-5 pl-sm-2 pr-sm-2 mt-5 pt-sm-4">
                        <h2 class="text-center title t-blue pb-2" >Apoyo Institucional</h2>
                        <VueSlickCarousel :centerMode="event.institutional_support.length < 4 ? true:false" class="pt-4" v-bind="slickSupports" >
                            <div v-for="activo in event.institutional_support" :key="activo.id"><a :href="activo.institutional_support_link" target="blank"><img :src="activo.institutional_support_image" alt=""></a></div>                        
                        </VueSlickCarousel>                   
                  </div>
                  <div class="container mt-md-4">
                    <b-card no-body class="overflow-hidden horizontal-card ml-sm-5 mr-sm-5">
                          <b-row no-gutters>                         
                              <b-col sm="12" md="12" lg="6">
                                  <b-card-body class="pt-5">
                                  <b-card-text>
                                      <h3 class="pl-3 pl-lg-4 ml-lg-2">{{information.benefit}}</h3>
                                  <ul>
                                      <li v-for="benefit in listBenefit" :key="benefit">{{ benefit }}</li>
                                  </ul>
                                  </b-card-text>                                                                
                                  </b-card-body>
                              </b-col>
                              <b-col sm="12" md="12" lg="6" class="bgImg" :style="`background-image:url(${information.image_benefit})`">
                                  <!-- <b-card-img src="/images/webinar-img.png" alt="Image" class="rounded-0"></b-card-img>                             -->
                              </b-col>
                          </b-row>
                      </b-card>

                      <b-card no-body class="overflow-hidden horizontal-card second-card-horizontal ml-sm-5 mr-sm-5 mt-5">
                          <b-row no-gutters>
                              <b-col sm="12" md="12" lg="6" class="bgImg" :style="`background-image:url(${information.image_structure})`">                                  
                              </b-col>
                              <b-col sm="12" md="12" lg="6">
                                  <b-card-body class="pt-5">
                                    <b-card-text>
                                      <h3 class="pl-3 pl-lg-4 ml-lg-2">{{information.structure}}</h3>
                                    <ul>
                                        <li v-for="structure in splitedStructure" :key="structure">{{ structure }}</li>
                                    </ul>
                                    </b-card-text>                                                               
                                  </b-card-body>
                              </b-col>
                          </b-row>
                      </b-card>

                      
                  </div>
                </div>
                </template>
                </client-only>
                
            </b-tab>            
            <b-tab title="Programa" @click="goToNextEvent">
               <client-only>
                  <div class="container program">

                  <div class="d-block d-lg-none">
                    <div class="dropdown-zone mb-0" >
                      <b-dropdown id="dropdown-asosiacion" :text="dateText" class="dropdown-program d-block d-lg-none mx-auto">
                          <b-dropdown-item v-for="day in eventsDay" :key="day.id" :class="daySelected == day.register_date ? 'selected':''" @click="selectDay(day)">{{day}}</b-dropdown-item>              
                      </b-dropdown>
                    </div>

                    <div class="info-date-program">
                         <div class="pl-1 pr-1" v-for="detail in event.program[0].day" v-show="daySelected == detail.register_date" :key="detail.id">
                          <h4 class="text-center t-blue">{{detail.text}}</h4>     
                          <table class="table program-table">                     
                            <tbody>
                              <tr class="tr-content" v-for="schedule in detail.schedule" :key="schedule.id">                                                                                                
                                <td class="t-blue">
                                  <table>
                                    <tr>
                                      <td class="t-blue">
                                        <div class="clock-box text-center">
                                          <b-icon icon="clock" aria-hidden="true"></b-icon> {{schedule.schedule}}
                                        </div>
                                      </td>
                                    </tr>
                                    <tr v-for="detail in schedule.detail" :key="detail.id">
                                      <td class="t-blue content-noline">
                                        <div class="media position-relative">
                                          <div class="link-refer d-flex flex-row align-self-start pr-1 pb-3">
                                            <div class="d-flex flex-column align-self-end pr-1 content-flags">
                                              <img v-if="detail.icon" :src="detail.icon" class="flag" alt="">
                                              <a v-if="detail.linkedin" :href="detail.linkedin" target="_blank"><img src="/images/linkedin.png" alt=""></a>
                                            </div>
                                            <img v-if="detail.image" :src="detail.image" class="mr-3 img-people">
                                          </div>                                                                              
                                          <div class="media-body" :class="detail.image == '' ? 'no-image':''">
                                            <p class="mt-0 t-blue font-weight-bold details" v-html="detail.text"></p>
                                          </div>
                                        </div>
                                      </td>
                                    </tr>
                                  </table>
                                </td>
                              </tr>                                                          
                            </tbody>
                          </table>
                    </div>  
                    </div>
                  </div>

                  <VueSlickCarousel class="pt-4 ml-5 mr-5 d-none d-lg-block" v-bind="slickOptionsProgram" ref="c2" :speed="eventsDay.length > 5 ? 400:1" @beforeChange="checkChange" :asNavFor="$refs.c1">                            
                    <div class="p-3 calendar-slide" v-for="day in eventsDay" @click="selectDay(day)" :key="day.id">
                      <b-icon icon="calendar" aria-hidden="true"></b-icon> <b> {{day}}</b>
                    </div>              
                  </VueSlickCarousel>  
                  <VueSlickCarousel class="desktop-table pt-4 ml-5 mr-5 d-none d-lg-block" v-bind="slickOptionsProgramIntern" ref="c1" :asNavFor="$refs.c2">                            
                    <div>
                      <div class="pl-lg-5 pr-lg-1 eventDay" v-for="detail in event.program[0].day" :class="daySelected == detail.register_date ? 'showingEvent':''" :key="detail.id">
                          <h4 class="text-left t-blue">{{detail.text}}</h4>     
                          <table class="table program-table">                     
                            <tbody>
                              <tr class="tr-content" v-for="schedule in detail.schedule" :key="schedule.id">                                                                
                                <td class="t-blue">
                                  <div class="clock-box">
                                    <b-icon icon="clock" aria-hidden="true"></b-icon> {{schedule.schedule}}
                                  </div>
                                </td>
                                <td class="t-blue">
                                  <table>
                                    <tr v-for="detail in schedule.detail" :key="detail.id">
                                      <td class="t-blue content-noline">
                                        <div class="media position-relative">
                                          <div class="link-refer d-flex flex-column align-self-end pr-1 pb-2">
                                           <div class="d-flex flex-column align-self-end pr-1 content-flags">
                                              <img v-if="detail.icon" :src="detail.icon" class="flag" alt="">
                                              <a v-if="detail.linkedin" :href="detail.linkedin" target="_blank"><img src="/images/linkedin.png" alt=""></a>
                                            </div>
                                          </div>                                    
                                          <img  v-if="detail.image" :src="detail.image" class="mr-3 img-people">
                                          <div class="media-body" :class="detail.image == '' ? 'no-image':''">
                                            <h5 class="mt-0 t-blue" v-html="detail.text"></h5>                                                                              
                                          </div>
                                        </div>
                                      </td>
                                    </tr>
                                  </table>
                                </td>
                              </tr>                                                          
                            </tbody>
                          </table>
                    </div>  
                    </div>            
                  </VueSlickCarousel>  
                </div>
                <div class="bg-yellow-webinar evento-intern" v-if="event.program[0].text">
                  <div class="container pt-5 pb-5">
                      <h4 class="text-center t-blue" v-html="event.program[0].text">
                          
                      </h4>                                
                  </div>                        
                </div>
               </client-only>
            </b-tab>
            <b-tab title="Inscríbete"  :class="inscriptionShow ? '':'bg-white-rounded'">
              <h1 class="text-center title ">{{event.inscription[0].title}}</h1>
              <client-only>
                <div class="container tarifas-table d-block d-sm-none">
                <div class="dropdown-zone mb-0">
                  <p class="float-sm-left text-center text-sm-left ml-md-3 mr-2 t-blue font-weight-bold pt-3 mt-1 t-barlow-bold mb-0">Tarifas: </p>
                  <b-dropdown  :text="tariffSelected" class="d-block d-sm-none mx-auto float-left dropdown-tariff">
                      <b-dropdown-item v-for="tariff in event.inscription[0].tariff" :class="tariff.tariff == tariffSelected ? 'selected':''" :key="tariff.id" @click="selectTariff(tariff.tariff)">{{tariff.tariff}}</b-dropdown-item>              
                  </b-dropdown>
                </div>

                 <table class="table table-bordered text-center">
                  <thead>
                    <tr>                      
                      <th scope="col">Individual</th>
                      <th scope="col">Coorporativo</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr v-for="tariff in event.inscription[0].tariff" v-show="tariff.tariff == tariffSelected" :key="tariff.id">                                            
                      <td>{{tariff.individual}}</td>
                      <td>{{tariff.comparative}}</td>
                    </tr>                   
                  </tbody>
                </table>
                <p class="text-left t-blue font-weight-bold">{{event.inscription[0].note}}</p>
              </div>
              <div class="container tarifas-table d-none d-sm-block">
                 <table class="table table-bordered text-center">
                  <thead>
                    <tr>
                      <th scope="col">Tarifa</th>
                      <th scope="col">Individual</th>
                      <th scope="col">Coorporativo</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr v-for="tariff in event.inscription[0].tariff" :key="tariff.id">                      
                      <td>{{tariff.tariff}}</td>
                      <td>{{tariff.individual}}</td>
                      <td>{{tariff.comparative}}</td>
                    </tr>                   
                  </tbody>
                </table>
                <p class="text-center t-blue font-weight-bold">{{event.inscription[0].note}}</p>
              </div>
              <div class="container mt-4 pb-4 pb-sm-0">
                    <div class="accordion voceros voceros-mobile" role="tablist">
                      <b-card no-body class="mb-1">
                          <b-card-header header-tag="header" role="tab">
                              <b-button @click="inscriptionShow = false" class="accordion-btn d-flex justify-content-between accordion-1"  block v-b-toggle="'event-1'">
                                  <span class="pl-sm-5 pl-3"><b>Consideraciones para las tarifas</b></span>                                  
                                  <span>
                                      <b-icon icon="chevron-down" class="mr-3" aria-hidden="true"></b-icon>
                                  </span>
                              </b-button>
                          </b-card-header>
                          <b-collapse id="event-1"  accordion="my-accordion" role="tabpanel">
                              <b-card-body>                             
                                <p class="pt-3 pt-lg-1 pl-1 t-blue font-weight-bold pl-sm-4 pr-sm-4 ml-sm-3 mr-sm-3" v-html="event.inscription[0].considerations"></p>
                              </b-card-body>
                          </b-collapse>
                      </b-card>
                      <b-card no-body class="mb-1">
                          <b-card-header header-tag="header" role="tab">
                              <b-button @click="inscriptionShow = !inscriptionShow" class="accordion-btn d-flex justify-content-between accordion-2"  block v-b-toggle="'event-2'">
                                  <span class="pl-sm-5 pl-3"><b>Inscríbete aquí</b></span>                                  
                                  <span>
                                      <b-icon icon="chevron-down" class="mr-3" aria-hidden="true"></b-icon>
                                  </span>
                              </b-button>
                          </b-card-header>
                          <b-collapse id="event-2" class="steps-accordion"  accordion="my-accordion" role="tabpanel">
                              <b-card-body> 
                                    <div class="mt-3 mt-sm-0 pt-4 mt-lg-1 pt-lg-3 pb-1 pt-sm-1 mx-auto d-flex justify-content-center">
                                      <span :class="inscripcion == 'uno' ? 'active':inscripcion == 'dos' ? 'active setted':''" class="steps mr-4"><b-icon icon="check" class="mr-3" aria-hidden="true"></b-icon> Paso 1</span>
                                      <span :class="inscripcion == 'dos' ? 'active':''" class="steps"><b-icon icon="check" class="mr-3" aria-hidden="true"></b-icon> Paso 2</span>
                                    </div>                               
                              </b-card-body>
                          </b-collapse>
                      </b-card>
                    </div>
              </div>                
              <div class="form-inscripcion bg-gray mt-3" v-if="inscripcion != '' && inscriptionShow">
                  <div v-show="inscripcion == 'uno'">         
                   <div class="container">
                      <b-form-tags                        
                        v-model="personalDataPills"
                        tag-variant="info"
                        tag-pills
                        size="lg"
                        separator=" "                      
                        class="mb-4 tagsEvents pb-3"
                        v-if="personalDataPills"
                      ></b-form-tags>
                      <ValidationObserver mode="passive" ref="stepOne">
                      <b-form ref="personalInformation"  class="col-12 row mx-auto pl-lg-0 pr-lg-0" :class="!personalDataPills.length ?'mt-4':''">
                            <div class="col-12 col-md-6 pl-lg-0">                                                   
                            <b-form-group>
                              <ValidationProvider rules="excluded:null|required" name="Tarifa" v-slot="{ errors, invalid, dirty }">
                              <b-form-select ref="tarif" v-model="formInscripcion.personalInfo.tariff" :class="invalid && dirty || errors[0] ? 'invalid-input':''" :options="Tarifasoptions"></b-form-select>
                                <span class="msg-error combo-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                            </b-form-group>
                            <b-form-group>
                              <ValidationProvider :rules="`alpha_spaces|required`" name="Nombre" v-slot="{ errors,invalid,dirty }">
                                <b-form-input
                                id="Fullname"
                                v-model="formInscripcion.personalInfo.name"
                                placeholder="Nombres *"
                                maxlength="30"
                                :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                @keypress="onlyLetters"
                                required
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                            </b-form-group>
                              <b-form-group>
                                <ValidationProvider rules="alpha_spaces|required" name="Apellidos" v-slot="{ errors,invalid,dirty }">
                                <b-form-input
                                id="Fullname"
                                v-model="formInscripcion.personalInfo.last_name"
                                placeholder="Apellidos *"
                                maxlength="30"
                                :class="invalid && dirty || errors[0]  ? 'invalid-input':''"
                                @keypress="onlyLetters"
                                required
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                                </ValidationProvider>
                            </b-form-group>
                            <b-form-group>
                                <b-form-select v-model="formInscripcion.personalInfo.gender" :options="gender"></b-form-select>
                            </b-form-group>

                            <b-form-group>
                              <ValidationProvider rules="numeric|min:8|max:8" name="DNI" v-slot="{ errors,invalid }">
                                <b-form-input
                                id="document_number"
                                v-model="formInscripcion.personalInfo.document_number"                                                                
                                type="tel"
                                maxlength="8"
                                :class="invalid ? 'invalid-input':''"
                                @keypress="onlyNumber"
                                placeholder="DNI"                                
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                                </ValidationProvider>
                            </b-form-group>      
                            <b-form-group>
                              <ValidationProvider rules="min:2" name="Empresa" v-slot="{ errors,invalid }">
                                <b-form-input
                                id="input-2"
                                v-model="formInscripcion.personalInfo.business_name"
                                placeholder="Empresa"  
                                :class="invalid ? 'invalid-input':''"
                                maxlength="40"                              
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                                </ValidationProvider>
                            </b-form-group>
                            <b-form-group>
                              <ValidationProvider rules="min:2|alpha_spaces" name="Cargo" v-slot="{ errors,invalid }">
                                <b-form-input
                                id="input-2"
                                v-model="formInscripcion.personalInfo.place"
                                placeholder="Cargo"  
                                :class="invalid ? 'invalid-input':''"
                                maxlength="30"
                                @keypress="onlyLetters"                              
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                                </ValidationProvider>
                            </b-form-group>  
                            <b-form-group>
                              <ValidationProvider rules="min:3" name="Dirección centro laboral" v-slot="{ errors,invalid }">
                                <b-form-input
                                id="input-2"
                                v-model="formInscripcion.personalInfo.address"
                                placeholder="Dirección centro laboral" 
                                :class="invalid ? 'invalid-input':''" 
                                maxlength="100"                              
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                            </b-form-group>                                                
                        </div>
                        <div class="col-12 col-md-6 pr-lg-0">                                            
                            <b-form-group>
                              <ValidationProvider rules="alpha_spaces|required" name="Distrito" v-slot="{ errors,invalid,dirty }">
                                <b-form-input
                                id="input-2"
                                v-model="formInscripcion.personalInfo.district"
                                :class="invalid && dirty || errors[0]  ? 'invalid-input':''"
                                placeholder="Distrito *"    
                                maxlength="50"
                                @keypress="onlyLetters"                            
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                            </b-form-group>
                            <b-form-group>
                              <ValidationProvider rules="alpha_spaces|required" name="Ciudad" v-slot="{ errors,invalid,dirty }">
                                <b-form-input
                                id="input-2"
                                v-model="formInscripcion.personalInfo.province"
                                :class="invalid && dirty || errors[0]  ? 'invalid-input':''"
                                placeholder="Ciudad *"  
                                maxlength="50"
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                            </b-form-group>    
                            <b-form-group>
                              <ValidationProvider rules="excluded:null|required" name="País" v-slot="{ errors,invalid,dirty }">
                                 <b-form-select :class="invalid && dirty || errors[0] ? 'invalid-input':''" v-model="formInscripcion.personalInfo.country">
                                  <b-form-select-option :value="null" disabled>País *</b-form-select-option>
                                <b-form-select-option v-for="country in $store.getters['getAllCountries']" :key="country.code"  :value="country.name">{{country.name}}</b-form-select-option>                                 
                                </b-form-select>
                                <span class="msg-error combo-error country-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                            </b-form-group>   
                            <b-form-group>
                              <ValidationProvider rules="numeric|min:6|max:7" name="Teléfono" v-slot="{ errors,invalid }">
                                <b-form-input
                                id="input-2"
                                v-model="formInscripcion.personalInfo.phone"
                                placeholder="Teléfono"
                                @keypress="onlyNumber"
                                :class="invalid ? 'invalid-input':''"
                                type="tel"
                                maxlength="7"                                
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                            </b-form-group>  
                            <b-form-group>
                              <ValidationProvider rules="min:3" name="Anexo" v-slot="{ errors,invalid }">
                                <b-form-input
                                id="input-2"
                                v-model="formInscripcion.personalInfo.annexed"
                                placeholder="Anexo"  
                                type="tel"
                                @keypress="onlyAnnexed"
                                :class="invalid ? 'invalid-input':''"
                                maxlength="30"                             
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                            </b-form-group>                               
                            <b-form-group>
                              <ValidationProvider :rules="{ required:true,numeric: true,min: 9,max: 9, regex: /^([9]{1})([0-9]{1})/ }" name="Celular" v-slot="{ errors,invalid,dirty }">
                                <b-form-input
                                id="input-2"
                                v-model="formInscripcion.personalInfo.mobile"
                                maxlength="9"
                                type="tel"
                                :class="invalid && dirty || errors[0] ? 'invalid-input':''"
                                @keypress="onlyNumber"
                                placeholder="Celular *"
                                @change="minimalCustomerData"
                                required
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                            </b-form-group>   
                            <b-form-group>
                              <ValidationProvider  :rules="{required:true,email:true}" name="Correo principal" v-slot="{ errors,invalid, dirty }">
                                <b-form-input
                                id="input-2"
                                v-model="formInscripcion.personalInfo.main_email"
                                placeholder="Mail *"
                                @keypress="emailValidator"
                                type="email"
                                :class="invalid && dirty || errors[0]  ? 'invalid-input':''"
                                maxlength="50"
                                required
                                ></b-form-input>
                                <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                            </b-form-group>                  
                        </div>                    
                      </b-form>
                      </ValidationObserver>
                   </div>
                  </div>
                  <div v-show="inscripcion == 'dos'">
                     <div class="container">
                       <ValidationObserver ref="stepTwo">
                        <b-form   class="col-12">
                          <h4 class="text-sm-left text-center t-blue pl-sm-4 pb-4">Datos de facturación </h4>
                          <div class="facturacion row col-12">
                            <div class="col-12 col-md-6">                                                                              
                              <b-form-group>
                                <ValidationProvider rules="min:2" name="Razón social" v-slot="{ errors,invalid }">
                                  <b-form-input
                                  id="Fullname"
                                  v-model="formInscripcion.billing.responsiblePayment.socialReason"
                                  placeholder="Razón Social"
                                  :class="invalid ? 'invalid-input':''"
                                  maxlength="50"
                                  required
                                  ></b-form-input>
                                  <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                              </b-form-group>
                              <b-form-group>
                                <ValidationProvider rules="numeric|min:11|max:11" name="RUC" v-slot="{ errors,invalid }">
                                  <b-form-input                                  
                                  v-model="formInscripcion.billing.ruc"
                                  placeholder="RUC"
                                  :class="invalid ? 'invalid-input':''"
                                  maxlength="11"
                                  @keypress="onlyNumber"
                                  type="tel"
                                  required
                                  ></b-form-input>
                                  <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                              </b-form-group>   
                              <div class="row order">
                                <p class="t-blue pr-sm-3 ml-3 pl-1 font-weight-bold">Genera orden de compra</p>
                                <b-form-radio-group class="steps-checkbox radios">
                                  <b-form-radio v-model="formInscripcion.billing.purchaseOrder" name="some-radios" :value="true">Si</b-form-radio>
                                  <b-form-radio v-model="formInscripcion.billing.purchaseOrder" name="some-radios" :value="false">No</b-form-radio>
                                </b-form-radio-group>
                              </div>
                            </div>
                            <div class="col-12 col-md-6">                                                                        
                              <b-form-group>
                                <ValidationProvider rules="min:3" name="Mensaje" v-slot="{ errors }">
                                  <b-form-textarea
                                      v-model="formInscripcion.billing.responsiblePayment.message"
                                      id="textarea-input"
                                      placeholder="Domicilio legal de la empresa"
                                      rows="4"
                                      maxlength="500"
                                      class="message-dom pb-3"
                                  ></b-form-textarea>
                                  <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                              </b-form-group>                  
                            </div>   
                          </div>    
                          <h4 class="text-sm-left text-center t-blue pt-3 pl-sm-4 pb-4">Responsable del pago</h4>    
                          <div class="responsable-pago row col-12">
                            <div class="col-12 col-md-6">
                              <b-form-group>
                                <ValidationProvider rules="alpha_spaces|min:2|required" name="Nombre completo" v-slot="{ errors,invalid,dirty }">
                                  <b-form-input                                  
                                  v-model="formInscripcion.billing.responsiblePayment.responsibleName"
                                  placeholder="Nombre completo *"
                                  :class="invalid && dirty || errors[0]  ? 'invalid-input':''"
                                  maxlength="40"
                                  @keypress="onlyLetters"
                                  required
                                  ></b-form-input>
                                  <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                              </b-form-group>
                              <b-form-group>
                                <ValidationProvider :rules="{required:true,email:true}" name="Correo del responsable" v-slot="{ errors,invalid,dirty }">
                                  <b-form-input                                  
                                  v-model="formInscripcion.billing.responsiblePayment.responsibleEmail"
                                  placeholder="Correo electrónico del responsable *"
                                  @keypress="emailValidator"
                                  type="email"
                                  :class="invalid && dirty || errors[0]  ? 'invalid-input':''"
                                  required
                                  ></b-form-input>
                                  <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                              </b-form-group>   
                              <b-form-group>
                                <ValidationProvider :rules="{required:true,email:true}"  name="Correo para enviar factura" v-slot="{ errors,invalid, dirty }">
                                  <b-form-input                                  
                                  v-model="formInscripcion.billing.responsiblePayment.billingEmail"
                                  placeholder="Correo electrónico para enviar factura *"
                                  @keypress="emailValidator"
                                  type="email"
                                  :class="invalid && dirty || errors[0]  ? 'invalid-input':''"
                                  required
                                  ></b-form-input>
                                  <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                              </b-form-group>                                                                  
                            </div>
                            <div class="col-12 col-md-6">                                                                        
                              <b-form-group>
                                <ValidationProvider rules="numeric|min:6|max:7|required" name="Teléfono" v-slot="{ errors,invalid, dirty }">
                                  <b-form-input
                                  id="input-2"
                                  v-model="formInscripcion.billing.responsiblePayment.phone"
                                  placeholder="Teléfono *"
                                  :class="invalid && dirty || errors[0]  ? 'invalid-input':''"
                                  type="tel"
                                  @keypress="onlyNumber"
                                  maxlength="7"
                                  required
                                  ></b-form-input>
                                  <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                              </b-form-group>     
                              <b-form-group>
                                <ValidationProvider rules="min:3|required" name="Anexo" v-slot="{ errors,invalid,dirty }">
                                  <b-form-input
                                  id="input-2"
                                  v-model="formInscripcion.billing.responsiblePayment.annexed"
                                  placeholder="Anexo *"
                                  type="tel"
                                  :class="invalid && dirty || errors[0]  ? 'invalid-input':''"
                                  @keypress="onlyAnnexed"
                                  maxlength="30"
                                  required
                                  ></b-form-input>
                                  <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                              </b-form-group>  
                              <b-form-group>
                                <ValidationProvider  :rules="{ required: true, numeric: true, min: 9, max: 9, regex: /^([9]{1})([0-9]{1})/ }" name="celular" v-slot="{ errors,invalid, dirty }">
                                  <b-form-input
                                  id="input-2"
                                  v-model="formInscripcion.billing.responsiblePayment.cellphone"
                                  placeholder="Celular *"
                                  type="tel"
                                  @keypress="onlyNumber"
                                  :class="invalid && dirty || errors[0]  ? 'invalid-input':''"
                                  maxlength="9"
                                  required
                                  ></b-form-input>
                                  <span class="msg-error">{{ errors[0] }}</span>
                              </ValidationProvider>
                              </b-form-group>               
                            </div>   
                          </div>
                          <h4 class="text-sm-left text-center t-blue pt-3 pl-sm-4 pb-4">¿Cómo te enteraste de nuestro evento? (*)</h4>    
                          <div class="medias-eventos row col-12">                          
                            <div class="col-12">
                                <b-form-group class="steps-checkbox socials-find">
                                  <div class="d-flex justify-content-start flex-row">
                                    <b-form-checkbox required v-model="formInscripcion.billing.howFindout.facebook" class="pr-sm-5 png-img"><img src="/images/facebook-blue.png" alt=""></b-form-checkbox>
                                    <b-form-checkbox required v-model="formInscripcion.billing.howFindout.linkedin" class="pr-sm-5 png-img"><img src="/images/linkedin-blue.png" alt=""></b-form-checkbox>
                                    <b-form-checkbox required v-model="formInscripcion.billing.howFindout.twitter" class="pr-sm-5 png-img"><img src="/images/twitter-blue.png" alt=""></b-form-checkbox>
                                    <b-form-checkbox required v-model="formInscripcion.billing.howFindout.webs" class="pr-sm-5">Otras webs</b-form-checkbox>
                                    <b-form-checkbox required v-model="formInscripcion.billing.howFindout.others" class="pr-sm-5">Otros</b-form-checkbox>
                                  </div>
                                </b-form-group>     
                                <span class="msg-error ml-3 ml-lg-0">{{ textHowFind }}</span>                           
                            </div>   
                          </div>              
                        </b-form>
                      </ValidationObserver>
                   </div>
                 </div>  
                <div class="d-flex justify-content-center flex-sm-row pt-4 pt-md-1 flex-column pb-2">
                  <p class="msg-error msg-blue" v-show="inscripcion == 'uno'">Puede agregar más participantes o continuar con los datos de facturación</p>
                </div>             
                <div v-show="inscripcion != false" class="d-flex justify-content-center flex-sm-row flex-column mt-4">
                  <button class="btn btn-global btn-pink ml-sm-2 mr-sm-2 add-customer" @click.prevent="addCustomerValidation" v-if="inscripcion != 'dos'"><b-icon icon="plus-circle-fill" aria-hidden="true"></b-icon> Agregar participante</button>
                  <button class="btn btn-global btn-pink ml-sm-2 mr-sm-2 min-width-btn"  v-if="inscripcion != 'dos'" @click.prevent="oneCustomerValidation">Continuar</button>
                  <button @click.prevent="sendInscription" class="btn btn-global btn-pink ml-sm-2 mr-sm-2" v-if="inscripcion == 'dos'">Enviar</button>                  
                </div>
                <p class="alert-msj mt-3 ml-0" v-show="alertmsj">Debes completar los campos obligatorios (*)</p>                                
              </div> 
              </client-only>           
            </b-tab>
            <b-tab title="Auspiciadores" class="pl-0 pr-0 mb-5">
                <client-only>
                  <div class="mt-1 mt-sm-3 franja-yellow text-center mb-4 mb-lg-5">
                  <p class="t-blue pl-4 pr-4 pl-sm-3 pr-sm-3 mb-1" v-html="event.sponsor[0].text"></p>
                </div>
                <div class="container d-none d-lg-block" v-for="sponsor in event.sponsor" :key="sponsor.id">
                   <table class="table table-bordered no-border-table table-responsive">
                  <thead>
                    <tr>
                      <th>¿Deseas ser auspiciador?</th>
                      <th class="highlight-th">
                        <div class="rounded-highlight">
                          <b>{{event.sponsor[0].category_one_name}}</b> <br> <p class="pt-3 mb-1">inversión</p> <b>{{event.sponsor[0].category_one_invest}}</b>
                        </div></th>
                      <th v-if="event.sponsor[0].category_two_name" class="highlight-th" >
                        <div class="rounded-highlight" style="background-color:#4fc5e9c7">
                          <b>{{event.sponsor[0].category_two_name}}</b> <br> <p class="pt-3 mb-1">inversión</p> <b>{{event.sponsor[0].category_two_invest}}</b>
                        </div>  
                      </th>
                      <th class="highlight-th" >
                        <div v-if="event.sponsor[0].category_three_name" class="rounded-highlight" style="background-color:#4fc5e987">
                          <b>{{event.sponsor[0].category_three_name}}</b> <br> <p class="pt-3 mb-1">inversión</p> <b>{{event.sponsor[0].category_three_invest}}</b>
                        </div>
                      </th>
                      <th class="highlight-th" >
                        <div v-if="event.sponsor[0].category_four_name" class="rounded-highlight" style="background-color:#4fc5e96e">
                          <b>{{event.sponsor[0].category_four_name}}</b> <br> <p class="pt-3 mb-1">inversión</p> <b>{{event.sponsor[0].category_four_invest}}</b>
                        </div>
                      </th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr colspan="5"><b>¿Qué incluye?</b></tr>
                    <tr v-for="detail in event.sponsor[0].detail" :key="detail.id">
                      <td>{{detail.about}}</td>
                      <td><b-icon v-if="detail.category_one" icon="check" aria-hidden="true"></b-icon></td>
                      <td v-if="event.sponsor[0].category_two_name"><b-icon style="color:#4fc5e9c7" v-if="detail.category_two" icon="check" aria-hidden="true"></b-icon></td>
                      <td v-if="event.sponsor[0].category_three_name"><b-icon style="color:#4fc5e987" v-if="detail.category_three" icon="check" aria-hidden="true"></b-icon></td>
                      <td v-if="event.sponsor[0].category_four_name"><b-icon style="color:#4fc5e96e" v-if="detail.category_four" icon="check" aria-hidden="true"></b-icon></td>
                    </tr>
                  
                  </tbody>
                </table>
                <b class="t-blue pl-sm-0 t-barlow-bold">*Ninguna de las tarifas incluyen IGV</b>
                </div>
                <div  class="container d-block d-lg-none">
                  <h2 class="title pl-5 pr-5 pt-0 pb-4 pt-lg-4">¿Deseas ser Auspiciador?</h2>
                   <div class="accordion voceros" role="tablist">
                      <b-card v-if="event.sponsor[0].category_one_name" no-body class="mb-1">
                          <b-card-header header-tag="header" role="tab">
                              <b-button class="accordion-btn d-flex justify-content-between accordion-1"  block v-b-toggle="'event-1'">
                                  <span class="pl-sm-5 pl-3 pt-3"><b>{{event.sponsor[0].category_one_name}}</b>
                                  <br>
                                  <p>Inversión: {{event.sponsor[0].category_one_invest}}</p></span>                                  
                                  <span>
                                      <b-icon icon="chevron-down" class="mr-3" aria-hidden="true"></b-icon>
                                  </span>
                              </b-button>
                          </b-card-header>
                          <b-collapse id="event-1"  accordion="my-accordion" role="tabpanel">
                              <b-card-body>                             
                                <ul class="pt-4 pb-3 pl-3 ml-1 pr-3">
                                  <li class="t-blue t-bold-600 pt-2 pb-3" v-for="category in event.sponsor[0].detail" :key="category.id" v-show="category.category_one">{{category.about}}</li>
                                </ul>
                              </b-card-body>
                          </b-collapse>
                        </b-card>
                      <b-card v-if="event.sponsor[0].category_two_name" no-body class="mb-1">
                          <b-card-header header-tag="header" role="tab">
                              <b-button class="accordion-btn d-flex justify-content-between accordion-2"  block v-b-toggle="'event-2'">
                                  <span class="pl-sm-5 pl-3 pt-3"><b>{{event.sponsor[0].category_two_name}}</b>
                                  <br>
                                  <p>Inversión: {{event.sponsor[0].category_two_invest}}</p></span>                                                                   
                                  <span>
                                      <b-icon icon="chevron-down" class="mr-3" aria-hidden="true"></b-icon>
                                  </span>
                              </b-button>
                          </b-card-header>
                          <b-collapse id="event-2"  accordion="my-accordion" role="tabpanel">
                              <b-card-body>                             
                                <ul class="pt-4 pb-3 pl-3 ml-1 pr-3">                                  
                                  <li class="t-blue pt-2 pb-3 t-bold-600" v-for="category in event.sponsor[0].detail" :key="category.id" v-show="category.category_two">{{category.about}}</li>
                                </ul>
                              </b-card-body>
                          </b-collapse>
                      </b-card>
                      <b-card v-if="event.sponsor[0].category_three_name" no-body class="mb-1">
                          <b-card-header header-tag="header" role="tab">
                              <b-button class="accordion-btn d-flex justify-content-between accordion-3"  block v-b-toggle="'event-3'">
                                  <span class="pl-sm-5 pl-3 pt-3"><b>{{event.sponsor[0].category_three_name}}</b>
                                  <br>
                                  <p>Inversión: {{event.sponsor[0].category_three_invest}}</p></span>                                                                                                     
                                  <span>
                                      <b-icon icon="chevron-down" class="mr-3" aria-hidden="true"></b-icon>
                                  </span>
                              </b-button>
                          </b-card-header>
                          <b-collapse id="event-3"  accordion="my-accordion" role="tabpanel">
                              <b-card-body>                             
                                <ul class="pt-4 pb-3 pl-3 ml-1 pr-3">                                  
                                  <li class="t-blue pt-2 pb-3 t-bold-600" v-for="category in event.sponsor[0].detail" :key="category.id" v-show="category.category_three">{{category.about}}</li>
                                </ul>
                              </b-card-body>
                          </b-collapse>
                      </b-card>
                       <b-card v-if="event.sponsor[0].category_four_name" no-body class="mb-1">
                          <b-card-header header-tag="header" role="tab">
                              <b-button class="accordion-btn d-flex justify-content-between accordion-4"  block v-b-toggle="'event-4'">
                                  <span class="pl-sm-5 pl-3 pt-3"><b>{{event.sponsor[0].category_four_name}}</b>
                                  <br>
                                  <p>Inversión: {{event.sponsor[0].category_four_invest}}</p></span>                                                                                                    
                                  <span>
                                      <b-icon icon="chevron-down" class="mr-3" aria-hidden="true"></b-icon>
                                  </span>
                              </b-button>
                          </b-card-header>
                          <b-collapse id="event-4"  accordion="my-accordion" role="tabpanel">
                              <b-card-body>                             
                               <ul class="pt-4 pb-3 pl-3 ml-1 pr-3">
                                  <li class="t-blue pt-2 pb-3 t-bold-600" v-for="category in event.sponsor[0].detail" :key="category.id" v-show="category.category_four">{{category.about}}</li>
                                </ul>
                              </b-card-body>
                          </b-collapse>
                      </b-card>
                    </div>
                </div>
                <contact-form :listCategory="listCategories" :originId="event.id" titleMotive="Categoría de auspicios" class="event-contact mt-4 pb-4" originData="SPONSOR" titleContact="Para mayor información sobre auspicios"></contact-form>
                <div class="container mt-5">
                    <h4 class="title pt-4">Auspiciadores</h4>
                    <div class="accordion voceros auspiciadores" role="tablist">
                      <b-card v-if="event.sponsor[0].category_one_name" no-body class="mb-1">
                          <b-card-header header-tag="header" role="tab">
                              <b-button class="accordion-btn d-flex justify-content-between accordion-1"  block v-b-toggle="'event-1'">
                                  <span class="pl-sm-5 pl-3"><b>{{event.sponsor[0].category_one_name}}</b></span>                                  
                                  <span>
                                      <b-icon icon="chevron-down" class="mr-3" aria-hidden="true"></b-icon>
                                  </span>
                              </b-button>
                          </b-card-header>
                          <b-collapse id="event-1"  accordion="my-accordion" role="tabpanel">
                              <b-card-body>                             
                              <div class="row pt-3 pb-3 pt-lg-2 pb-lg-2">
                                <div :style="`background-image:url('${sponsor.image}')`" class="category-img col-12 col-sm-6 col-lg-3 pt-3 pb-1" v-for="sponsor in event.sponsor[0].list" :key="sponsor.id" v-if="sponsor.category == 1">
                                  <div class="overlay-category">
                                    <b class="mx-auto text-center">{{sponsor.name}}</b>
                                    <p>{{sponsor.text}}</p>
                                    <a :href="sponsor.url" target="_blank">Visitar el sitio <b-icon icon="globe" class="mr-3" aria-hidden="true"></b-icon></a>
                                  </div>
                                </div>                                
                              </div>
                              </b-card-body>
                          </b-collapse>
                        </b-card>
                       <b-card v-if="event.sponsor[0].category_two_name" no-body class="mb-1">
                          <b-card-header header-tag="header" role="tab">
                              <b-button class="accordion-btn d-flex justify-content-between accordion-2"  block v-b-toggle="'event-2'">
                                  <span class="pl-sm-5 pl-3"><b>{{event.sponsor[0].category_two_name}}</b></span>                                  
                                  <span>
                                      <b-icon icon="chevron-down" class="mr-3" aria-hidden="true"></b-icon>
                                  </span>
                              </b-button>
                          </b-card-header>
                          <b-collapse id="event-2"  accordion="my-accordion" role="tabpanel">
                              <b-card-body>                             
                              <div class="row pt-3 pb-3 pt-lg-2 pb-lg-2">
                                <div :style="`background-image:url('${sponsor.image}')`" class="category-img col-12 col-sm-6 col-lg-3 pt-3 pb-1" v-for="sponsor in event.sponsor[0].list" :key="sponsor.id" v-if="sponsor.category == 2">
                                  <div class="overlay-category">
                                    <b class="mx-auto text-center">{{sponsor.name}}</b>
                                    <p>{{sponsor.text}}</p>
                                    <a :href="sponsor.url" target="_blank">Visitar el sitio <b-icon icon="globe" class="mr-3" aria-hidden="true"></b-icon></a>
                                  </div>
                                </div>                                
                              </div>
                              </b-card-body>
                          </b-collapse>
                        </b-card>
                      <b-card v-if="event.sponsor[0].category_three_name" no-body class="mb-1">
                          <b-card-header header-tag="header" role="tab">
                              <b-button class="accordion-btn d-flex justify-content-between accordion-3"  block v-b-toggle="'event-3'">
                                  <span class="pl-sm-5 pl-3"><b>{{event.sponsor[0].category_three_name}}</b></span>                                  
                                  <span>
                                      <b-icon icon="chevron-down" class="mr-3" aria-hidden="true"></b-icon>
                                  </span>
                              </b-button>
                          </b-card-header>
                          <b-collapse id="event-3"  accordion="my-accordion" role="tabpanel">
                              <b-card-body>                             
                              <div class="row pt-3 pb-3 pt-lg-2 pb-lg-2">
                                <div :style="`background-image:url('${sponsor.image}')`" class="category-img col-12 col-sm-6 col-lg-3 pt-3 pb-1" v-for="sponsor in event.sponsor[0].list" :key="sponsor.id" v-if="sponsor.category == 3">
                                  <div class="overlay-category">
                                    <b class="mx-auto text-center">{{sponsor.name}}</b>
                                    <p>{{sponsor.text}}</p>
                                    <a :href="sponsor.url" target="_blank">Visitar el sitio <b-icon icon="globe" class="mr-3" aria-hidden="true"></b-icon></a>
                                  </div>
                                </div>                                
                              </div>
                              </b-card-body>
                          </b-collapse>
                        </b-card>
                      <b-card v-if="event.sponsor[0].category_four_name" no-body class="mb-1">
                          <b-card-header header-tag="header" role="tab">
                              <b-button class="accordion-btn d-flex justify-content-between accordion-4"  block v-b-toggle="'event-4'">
                                  <span class="pl-sm-5 pl-3"><b>{{event.sponsor[0].category_four_name}}</b></span>                                  
                                  <span>
                                      <b-icon icon="chevron-down" class="mr-3" aria-hidden="true"></b-icon>
                                  </span>
                              </b-button>
                          </b-card-header>
                          <b-collapse id="event-4"  accordion="my-accordion" role="tabpanel">
                              <b-card-body>                             
                              <div class="row pt-3 pb-3 pt-lg-2 pb-lg-2">
                                <div :style="`background-image:url('${sponsor.image}')`" class="category-img col-12 col-sm-6 col-lg-3 pt-3 pb-1" v-for="sponsor in event.sponsor[0].list" :key="sponsor.id" v-if="sponsor.category == 4">
                                  <div class="overlay-category">
                                    <b class="mx-auto text-center">{{sponsor.name}}</b>
                                    <p>{{sponsor.text}}</p>
                                    <a :href="sponsor.url" target="_blank">Visitar el sitio <b-icon icon="globe" class="mr-3" aria-hidden="true"></b-icon></a>
                                  </div>
                                </div>                                
                              </div>
                              </b-card-body>
                          </b-collapse>
                        </b-card>
                    </div>
                </div>
                </client-only>
            </b-tab>
            <b-tab title="Contacto" :disabled="isTabDisabled(4, event.final_date)">
              <client-only>                
                <contact-form :listCategory="listCategories" :motive="true" :originId="event.id" titleMotive="Motivo" class="event-contact" originData="EVENT" titleContact="Contáctanos"></contact-form>
                <div class="bg-yellow-webinar down-contact" style="background-image:url(/images/abstract-logo-bg.svg)">
                    <div class="container pt-2 pb-4 pb-lg-0">
                      <div class="row">
                        <div class="information col-12 col-sm-6">
                        <b>Informes</b>
                        <p>{{event.contact[0].report_responsable}}</p>
                        <a target="_blank" :href="`mailto:${event.contact[0].report_email}`"><img src="/images/mail_blue.png" class="icon"> {{event.contact[0].report_email}}</a>
                      </div>
                      <div class="information col-12 col-sm-6">
                        <b>Auspicios</b>
                        <p>{{event.contact[0].auspice_responsable}}</p>
                        <a target="_blank" :href="`mailto:${event.contact[0].auspice_email}`"><img src="/images/mail_blue.png" class="icon"> {{event.contact[0].auspice_email}}</a>
                      </div>
                      </div>
                    </div>                        
                </div>
              </client-only>
            </b-tab>
        </b-tabs>                
    </div>
    <div v-else class="mt-5 pt-5 mb-5 pt-5 container d-flex justify-content-center">
      <b-spinner variant="primary" type="grow" label="Spinning"></b-spinner>
    </div>
    <div class="modal-info">                    
        <b-modal modal-class="modal-thanks" hide-header ref="my-modal" centered hide-footer>
        <div class="d-block text-center">
            <img src="/images/check-like.png" alt="">
            <h3>                
                <span>¡Gracias! Registro exitoso</span><br>
                Nos comunicaremos contigo
            </h3>
        </div>
        <b-button class="mt-3 bottom-btn-close" block @click="hideModalThanks">Cerrar</b-button>        
        </b-modal>
    </div>
  </div>
</template>

<script>
import socialFloat from '@/components/Globals/social-float';
import { ValidationObserver, ValidationProvider } from "vee-validate";
import contactForm from '@/components/Globals/ContactForm';
export default {
  components:{
      socialFloat,
      contactForm,
      ValidationObserver: ValidationObserver,
      ValidationProvider: ValidationProvider    
  },
   head() {
   if(this.event){
     return {
      title: this.event.title,
      meta: [
        { charset: 'utf-8' },
        { name: 'viewport', content: 'width=device-width, initial-scale=1' },
        {
          hid: 'keywords',
          name: 'keywords',
          content: this.event.seo_keyword
        },
         {
          hid: 'description',
          name: 'description',
          content: this.event.seo_description
        },        
        { hid: 'og:type', 
          name: 'og:type', 
          content: 'Evento'
        },
         { hid: 'og:url', 
          name: 'og:url', 
          content: this.baseUrl+'/evento/'+this.event.seo_url
        },
         { hid: 'og:title', 
          name: 'og:title', 
          content: this.event.title 
        },
        { hid: 'og:description', 
          name: 'og:description', 
          content: this.event.seo_description 
        },        
        { prefix:"og: http://ogp.me/ns#",
          hid: 'og:image', 
          name: 'og:image', 
          property:'og:image',
          content: this.event.seo_image 
        },
        { prefix:"og: http://ogp.me/ns#",
          hid: 'og:image', 
          name: 'og:image', 
          content: this.event.seo_image
        },    
        { hid: 'og:image', 
          name: 'og:image', 
          content: this.event.seo_image
        },    
        { hid: 'og:image', 
          prefix: 'og:http://ogp.me/ns#', 
          property:'og:image',
          content: this.event.seo_image
        },   
        { hid: 'og:image', 
          name: 'og:image', 
          content: this.event.seo_image
        },                     
        {
          hid: 'og:image:secure_url',
          property: 'og:image:secure_url',
          content: this.event.seo_image
        },
        {
          hid: 'og:image:alt',
          property: 'og:image:alt',
          content: 'Asbanc'
        },
        {
          hid: 'twitter:title',
          name: 'twitter:title',
          content: this.event.title
        },
        {
          hid: 'twitter:description',
          name: 'twitter:description',
          content: this.event.seo_description
        },
        {
          hid: 'twitter:image',
          name: 'twitter:image',
          content: this.event.seo_image
        },
        {
          hid: 'twitter:image:alt',
          name: 'twitter:image:alt',
          content: 'Asbanc'
        } 
      ], 
     }
   }
  },
  data(){
    return{
      showInfo:false,      
      daysLeft:0,
      notOk:true,
      alertmsj:false,   
      stepOnePass:false,
      minimalToContinue:false,
      support:[
        {
          id:1,
          institutional_support_image: 'https://desa01.asbsis.com/media/our_asociations/list_associations/Screenshot_3_ihYV7ZQ_5s1RdXR.jpg',
          institutional_support_link: 'https://google.com'
        },
        {
          id:2,
          institutional_support_image: 'https://desa01.asbsis.com/media/our_asociations/list_associations/Screenshot_3_ihYV7ZQ_5s1RdXR.jpg',
          institutional_support_link: 'https://google.com'
        },
        {
          id:3,
          institutional_support_image: 'https://desa01.asbsis.com/media/our_asociations/list_associations/Screenshot_3_ihYV7ZQ_5s1RdXR.jpg',
          institutional_support_link: 'https://google.com'
        },
        {
          id:4,
          institutional_support_image: 'https://desa01.asbsis.com/media/our_asociations/list_associations/Screenshot_3_ihYV7ZQ_5s1RdXR.jpg',
          institutional_support_link: 'https://google.com'
        },
        {
          id:5,
          institutional_support_image: 'https://desa01.asbsis.com/media/our_asociations/list_associations/Screenshot_3_ihYV7ZQ_5s1RdXR.jpg',
          institutional_support_link: 'https://google.com'
        }
      ],
      tabInfo:[
                {   
                    id:0,
                    title:'Información',                    
                },
                {   
                    id:1,
                    title:'Programa',                    
                },
                {   
                    id:2,
                    title:'Inscríbete',                    
                },
                {   
                    id:3,
                    title:'Auspiciadores',                    
                },
                {   
                    id:4,
                    title:'Contacto',                    
                }                
      ],
      events:[
        {
          id:1,
          title:' titulo',
          text:'lorem ipsum dolor',
          seo_url:'titulo'
        }
      ],
      event:[],
      structures:[],
      Benefits:[],
      Dirigidos:[],
      inscriptionShow:false,
      Slickdirigidos:{
                dots: false,
                focusOnSelect: true,
                infinite: true,
                speed: 1000,
                slidesToShow: 5,
                slidesToScroll: 5,
                touchThreshold: 5,
                centerMode:false,
                centerPadding:'20px',                
                arrows:true,   
                dots: true,                
                responsive: [
                    {
                    breakpoint: 1026,
                        settings: {
                            slidesToShow: 4,
                            slidesToScroll: 4,
                            infinite: true,
                            dots: true
                        }
                    },
                    {
                    breakpoint: 768,
                        settings: {
                            slidesToShow: 3,
                            slidesToScroll: 3,                            
                        }
                    },                    
                    {
                    breakpoint: 480,
                        settings: {
                            slidesToShow: 1,
                            slidesToScroll: 1,
                            centerMode: false
                        }
                    }]
      },
       slickOptions: {
                dots: false,
                focusOnSelect: true,
                infinite: true,
                speed: 2000,
                autoplay:true,
                slidesToShow: 4,
                slidesToScroll: 4,
                touchThreshold: 5,
                centerMode:false,
                centerPadding:'20px',                
                arrows:true,                   
                responsive: [
                    {
                    breakpoint: 1024,
                        settings: {
                            slidesToShow: 3,
                            slidesToScroll: 3,
                            infinite: true,
                            dots: true
                        }
                    },
                    {
                    breakpoint: 768,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,                            
                        }
                    },                    
                    {
                    breakpoint: 480,
                        settings: {
                            slidesToShow: 1,
                            slidesToScroll: 1,
                            centerMode: false
                        }
                    }]
      },
      slickSupports: {
        dots: false,
        focusOnSelect: false,
        infinite: true,
        speed: 500,
        slidesToShow: 4,
        slidesToScroll: 4,
        touchThreshold: 4,                
        arrows:true,      
        autoplay:true,
        autoplaySpeed: 2500,             
        responsive: [
            {
            breakpoint: 1024,
                settings: {
                    slidesToShow: 3,
                    slidesToScroll: 3,
                    infinite: true,                            
                }
            },  
            {
            breakpoint: 768,
                settings: {
                    slidesToShow: 2,
                    slidesToScroll: 2,
                    infinite: true,                            
                }
            },
            {
            breakpoint: 700,
                settings: {
                    slidesToShow: 2,
                    slidesToScroll: 2,
                    infinite: true,
                    centerMode: false,                            
                }
            },         
            {
            breakpoint: 480,
                settings: {
                    slidesToShow: 1,
                    slidesToScroll: 1,
                    centerMode: false,
                    arrows:true
                }
            }]
    },
      slickOptionsProgram:{
         dots: false,
                focusOnSelect: true,
                infinite: true,
                autoplay:false,
                slidesToShow: 5,
                slidesToScroll: 1,
                touchThreshold: 5,
                centerMode:false,
                centerPadding:'20px',                
                arrows:false,    
                draggable:false,              
                responsive: [
                    {
                    breakpoint: 1024,
                        settings: {
                            slidesToShow: 3,
                            slidesToScroll: 3,
                            infinite: true,
                            dots: true
                        }
                    },
                    {
                    breakpoint: 768,
                        settings: {
                            slidesToShow: 2,
                            slidesToScroll: 2,                            
                        }
                    },                    
                    {
                    breakpoint: 480,
                        settings: {
                            slidesToShow: 1,
                            slidesToScroll: 1,
                            centerMode: false
                        }
                    }]
      },
      slickOptionsProgramIntern:{
        dots: false,
        focusOnSelect: true,
        adaptiveHeight: true,
        infinite: true,
        speed: 10,
        slidesToShow: 1,
        slidesToScroll: 1,
        touchThreshold: 5,
        arrows:false,
        swipe:false,
        draggable:false,
        centerMode: true,
        responsive: [
          {
          breakpoint: 1026,
              settings: {                  
                  infinite: true,
                  dots: false,
                  centerMode: false,
              }
          },
          {
          breakpoint: 768,
              settings: {                  
                  centerMode: false
              }
          },                    
          {
          breakpoint: 480,
              settings: {                  
                  centerMode: false,
                  swipe:false,
                  draggable:false
              }
          }]
      },        
      Tarifasoptions:[
        {
          value:null,
          text:'Tarifa *',
          disabled:true
        },        
      ],
      gender:[{
          value:null,
          text:'Género',
        },
        {
          value:'MALE',
          text:'Masculino'
        },
        {
          value:'FEMALE',
          text:'Femenino'
      }],
        inscripcion:'uno',
        formInscripcion:
          {
            personalInfo:{
                tariff:null,
                district:'',
                city:'',
                country:null,
                name:'',
                last_name:'',
                gender:null,
                phone:'',
                place:'',
                document_number:'',
                province:'',                
                district:'',
                annexed:'',
                business:'',
                cellphone:'',
                position:'',
                email:'',
                addressWork:''
              },
            billing:{
              businessName:'',
              ruc:'',
              businessAddress:'',
              purchaseOrder:false,
              responsiblePayment:{
                socialReason:'',                
                phone:'',
                cellphone:'',                
                billingEmail:'',
                responsibleName:'',
                responsibleEmail:'',
                annexed:'',
                message:''
              },
              howFindout:{
                facebook:false,
                linkedin:false,
                twitter:false,
                webs:false,
                others:false
              }
            }
        },
        personalData:[],
        personalDataPills:[],
        events:[
            {
            id:1,
            title:' titulo',
            text:'lorem ipsum dolor',
            seo_url:'titulo'
            }
        ],
        form:{
            fullname:'',
            email:'',
            phone:'',            
            message:'',
            category:null
        },
        messageNotificationSponsor:'',
        SponsorCategories:{},
        politics:'',
        terms:'',
        politicsSponsor:'',
        termsSponsor:'',
        daySelected:'',
        tariffSelected:'',
        tabSelected:0,
        textHowFind:null,
        dateText:'Fecha'
    }
  },
  async asyncData({ $axios, route, store }) {
        const events = await $axios.$get(`events/?seo_url=${route.params.slug}`) 
        const countries = store.getters ['json/getAllCountries']
        const event = events[0]; 
        const baseUrl = process.env.baseUrl;               
        return { event,baseUrl,countries}
  },
  computed:{
        eventsDay(){                                  
          var filtered_array = [];
            for(var i =0; i < this.event.program[0].day.length; i++) {              
              if(filtered_array.indexOf(this.event.program[0].day[i].register_date) === -1) {                
                filtered_array.push(this.event.program[0].day[i].register_date)
              }
            }
          return filtered_array;
          
        },    
        listCategories(){
          const categories = {
            category_one: this.event.sponsor[0].category_one_name,
            category_two: this.event.sponsor[0].category_two_name,
            category_three: this.event.sponsor[0].category_three_name,
            category_four: this.event.sponsor[0].category_four_name,
          }
          return categories
        },
        splitedStructure(){
            let dir = this.event.information[0];            
            return this.structures = dir.tagging_structure.split('|');
        },
        listBenefit(){
            let dir = this.event.information[0];            
            return this.Benefits = dir.tagging_benefit.split('|');
        },
        dirigidos(){
            let dir = this.event.information[0];            
            return this.Dirigidos = dir.tagging.split('|');
        }
  },
  methods:{
      checkChange(oldSlideIndex, newSlideIndex) {
          if (newSlideIndex > oldSlideIndex) {
              this.$refs.c1.next();
          } else {
              this.$refs.c1.prev();
          }
      },
      simulateClick(elem) {
        var evt = new MouseEvent('click', {
          bubbles: true,
          cancelable: true,
          view: window
        });
        // If cancelled, don't dispatch our event
        var canceled = !elem.dispatchEvent(evt);
      },
      tariffLists(){        
        for(let tariff of this.event.inscription[0].tariff){                    
            this.Tarifasoptions.push({
                value:tariff.tariff,
                text:tariff.tariff                
            })
        }
      },
      goToNextEventMobile(id){
        (id == 1) ? this.selectDay(document.querySelector(`.program .slick-slide[data-index="${this.$refs.c2.initialSlide}"] .calendar-slide b`).textContent.replace(/ /g,'')): ''
      },
      goToNextEvent(){
        const initialSlide = document.querySelector(`.program .slick-slide[data-index="${this.$refs.c2.initialSlide}"] .calendar-slide`);
        const dropdownInitial = document.querySelector('.dropdown-program ul li .dropdown-item').text;
        this.simulateClick(initialSlide)
        
      },
      howFindoutCheck(){
          var findOut = this.formInscripcion.billing.howFindout;
          if(findOut.facebook || findOut.linkedin || findOut.twitter || findOut.webs || findOut.others){
            this.textHowFind = ''
            return true;
          }else{
            this.textHowFind = 'Indica al menos un lugar donde te hayas enterado del evento'
            return false;
          }
      },
      hideModalThanks() {
          this.$refs['my-modal'].hide()
      },
      showModal() {
          this.$refs['my-modal'].show()
      },    
    onlyNumber ($event) {            
        let keyCode = ($event.keyCode ? $event.keyCode : $event.which);
        if ((keyCode < 48 || keyCode > 57) && keyCode !== 46) { 
            $event.preventDefault();
        }
    },
    onlyAnnexed($event){
          var re = /^[0-9 +-]+$/.test($event.key);
          if (!re) {
              $event.preventDefault();
              return false;
          }
    },
    onlyLetters ($event) {         
        let keyCode = ($event.keyCode ? $event.keyCode : $event.which);              
        if (!(keyCode > 64 && keyCode < 91 || keyCode > 96 && keyCode < 123 || keyCode === 32 || keyCode === 241 || keyCode > 202 && keyCode < 251)) {                 
            $event.preventDefault();
        }
    },
    emailValidator($event){
        var re = /[A-Z0-9a-z@\._-]/.test($event.key);
        if (!re) {
            $event.preventDefault();
            return false;
        }
    },
    selectDay(date){
      this.dateText = date
      this.daySelected = date
    },
    selectTariff(tariff){
      this.tariffSelected = tariff
    },    
    async minimalCustomerData(){
      const Valid = await this.$refs.stepOne.validate();
      (Valid) ? this.minimalToContinue = true : this.minimalToContinue = false
    },
    async oneCustomerValidation(){
      this.minimalCustomerData();
      const Valid = await this.$refs.stepOne.validate();  
      if(this.personalDataPills.length > 0  && Valid || this.minimalToContinue && Valid){
        this.addCustomerValidation();
        this.inscripcion = 'dos';
      }
    },
    async addCustomerValidation(){
        const Valid = await this.$refs.stepOne.validate();        
       if(Valid){
          this.stepOnePass = true
          this.alertmsj = false
          var cus = {};  
          var customer = Object.assign(cus,this.formInscripcion.personalInfo)
          this.personalData.push(customer);
          this.personalDataPills.push(this.formInscripcion.personalInfo.name.split(' ')[0] + ' ' + this.formInscripcion.personalInfo.last_name.split(' ')[0])                    
          var self = this;
          Object.keys(this.formInscripcion.personalInfo).forEach(function(key,index) {
            self.formInscripcion.personalInfo[key] = null;            
          });
          this.$refs.stepOne.reset();
          this.$refs.personalInformation.reset(); 
          setTimeout(() => {            
            self.formInscripcion.personalInfo.tariff = null;
            self.formInscripcion.personalInfo.country = null;
            self.formInscripcion.personalInfo.gender = null;
          }, 300);
          
       }else{
         this.alertmsj = true
       }
    },    
    calculatingDayLefts(){
      var date = this.$moment(this.event.program[0].day[0].register_date);
      var current = this.$moment().format('YYYY-MM-DD')
      this.daysLeft = date.diff(current,'days')      
    },
    allFulled(){          
        if(this.terms && this.politics && this.form.fullname.length > 0 && this.form.email.length > 0 && this.form.phone.length > 0 && this.form.reason.length > 0){                
            this.notOk = false
        }else{                
            this.notOk = true
        }
    },
    hideModalSponsor() {
        this.$refs['sponsor-modal'].hide()
    },
    showModalSponsor() {
        this.$refs['sponsor-modal'].show()
    },
    contactSendSponsor(origin){
      var vm = this;
      var name = this.form.fullname      
      var data = {
          "array_to_create": [
              {
                  "register_date": this.event.register_date,
                      "origin": origin,
                      "title": this.form.category,
                      "motive": this.form.category,
                      "comment": this.form.message,
                      "state": 'REGISTERED',
                      "name": name,                      
                      "mobile": this.form.phone,
                      "email": this.form.email,
              }
          ]
      }

      if(vm.politicsSponsor == "accepted" && vm.termsSponsor == "accepted" && vm.form.fullname != '' && vm.form.phone != '' && vm.form.email != '' && vm.form.category != null){                
                vm.messageNotificationSponsor = ''
                vm.$axios.$post('contact/',data).then(function(response){                                       
                    if(response){          
                        vm.showModalSponsor()                                                                        
                        vm.sendtext = 'Enviar'
                        vm.form.fullname = ''
                        vm.form.category = null
                        vm.form.phone = ''
                        vm.form.message = ''
                        vm.form.email = ''                        
                    }else{
                        console.log('Algo ha sucedido..');
                    }           
                }); 
      }else{
          vm.messageNotificationSponsor = 'Debes completar los campos obligatorios (*)'
      }        
    },
    async sendInscription(){
      const ValidStepTwo = await this.$refs.stepTwo.validate();                 
      const data = 
        {          
          register_date:this.event.register_date,
          event: this.event.id,
          name: this.formInscripcion.billing.responsiblePayment.responsibleName,
          phone: this.formInscripcion.billing.responsiblePayment.phone,
          annexed: this.formInscripcion.billing.responsiblePayment.annexed,
          mobile: this.formInscripcion.billing.responsiblePayment.cellphone,
          main_email: this.formInscripcion.billing.responsiblePayment.responsibleEmail,
          secondary_email: this.formInscripcion.billing.responsiblePayment.billingEmail,
          business_name: this.formInscripcion.billing.responsiblePayment.socialReason,
          ruc: this.formInscripcion.billing.ruc,
          sale_order: this.formInscripcion.billing.purchaseOrder,          
          address:this.formInscripcion.billing.responsiblePayment.message,
          facebook: this.formInscripcion.billing.howFindout.facebook,
          linkedin: this.formInscripcion.billing.howFindout.linkedin,
          twitter: this.formInscripcion.billing.howFindout.twitter,
          web: this.formInscripcion.billing.howFindout.webs,
          other: this.formInscripcion.billing.howFindout.others,          
          customers:this.personalData
          };
          const vm = this;
          this.howFindoutCheck()
          if(ValidStepTwo && vm.stepOnePass && vm.textHowFind == ''){
            this.$axios.$post('event-register/',data).then(function(response){                        
                if(response){                                                                                                      
                    vm.showModal()
                    vm.formInscripcion.personalInfo.tariff = null
                    vm.formInscripcion.billing.howFindout.webs = false
                    vm.$refs.stepOne.reset();
                    vm.$refs.stepTwo.reset();                    
                    vm.formInscripcion.billing.responsiblePayment.responsibleName = ''
                    vm.formInscripcion.billing.responsiblePayment.phone = ''
                    vm.formInscripcion.billing.responsiblePayment.annexed = ''
                    vm.formInscripcion.billing.responsiblePayment.cellphone = ''
                    vm.formInscripcion.billing.responsiblePayment.responsibleEmail = ''
                    vm.formInscripcion.billing.responsiblePayment.billingEmail = ''
                    vm.formInscripcion.billing.responsiblePayment.socialReason = ''
                    vm.formInscripcion.billing.responsiblePayment.message = ''
                    vm.formInscripcion.billing.responsiblePayment.ruc = ''
                    vm.formInscripcion.billing.purchaseOrder = null
                    vm.formInscripcion.billing.ruc = ''
                    vm.formInscripcion.billing.howFindout.facebook = false
                    vm.formInscripcion.billing.howFindout.linkedin = false
                    vm.formInscripcion.billing.howFindout.twitter = false
                    vm.formInscripcion.billing.howFindout.others = false                                       
                    vm.inscripcion = 'uno'
                    vm.personalDataPills = [];
                    vm.personalData = [];
                    this.$refs.stepTwo.reset();
                }else{
                    console.log('Algo ha sucedido..');
                }           
            });  
          }
          
    },
    isTabDisabled(tabId, finalDate) {
      if (tabId === 4) {
        const today = new Date();
        const eventDate = new Date(finalDate);
        return eventDate < today; // Disable if final_date is older than today
      }
      return false; // All other tabs remain enabled
    },
  },
  watch: {    
    personalDataPills(newVal, oldVal) {
      const removed = oldVal.filter(v => !newVal.includes(v));
      if(removed && removed.length > 0) {        
        for(var num in this.personalData){          
          if(this.personalData[num].name.split(' ')[0] + ' ' + this.personalData[num].last_name.split(' ')[0] == removed){            
            var position = num;            
          }
        }
        // delete this.personalData[position];
        this.personalData.splice(position,position)
      }
    }
  },
  mounted(){
  setTimeout(() => {    
    this.calculatingDayLefts()        
    this.tariffLists();
    this.daySelected = this.event.program[0].day[0].register_date
    this.tariffSelected = this.event.inscription[0].tariff[0].tariff
    this.selectDay(document.querySelector(`.program .slick-slide[data-index="${this.$refs.c2.initialSlide}"] .calendar-slide b`).textContent.replace(/ /g,''))
  }, 1000);
  }
}
</script>

<style lang="scss">
  .event-intern{    
    .banner-gray{
      min-height: 486px;     
      .banner-text{
        margin:24% auto -15px;        
        display: flex;
        justify-content: center;
        align-items: center;
        align-content: center;
        span{
          font-size: 22px;
          line-height: 23px;
          font-family: "Barlow-bold";
          font-weight: 400;
          font-style: italic;
        }
        @media screen and (max-width:769px){
          margin:30% auto -20px;   
        }
        @media screen and (max-width:500px){
          margin:45% auto -20px;   
          padding-left:15px;
          padding-right:15px;
          span{
            line-height: 22px;
            font-size: 16px;
          }
        }
      } 
      .slide-sponsor{
        margin-top:0;
        margin-bottom: 0;
        padding-bottom: 0;
        .slick-track{
          margin:auto;
        }
        @media screen and (max-width:500px){
          .slick-next,.slick-prev{
            top:60%;
          }
        }
      }
      h4{
        text-transform: uppercase;
      }
      b{
        font-family: "Barlow";
      }
      background-color: #DADADA;
      background-position: center;
      border-radius:70px 10px 70px 10px;
      padding:25px 160px;      
      margin:0 auto;
      margin-top:15px;
      display:block;
      justify-content: center;
      background-repeat: no-repeat;
      background-size: cover;      
      position:relative;
      @media screen and (min-width:1022px) and (max-width:1025px) and (orientation:landscape){
        padding:25px 40px;
      }
      @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
        padding:25px 40px;
      }
      @media screen and (max-width:768px){
        padding:25px 40px;
      }
      @media screen and (max-width:600px){
        border-radius:0px 0px 30px 30px;
        padding:25px 0px;
        width:95%;
        min-height:330px;
      }
    }
  }

  .info-date-program{
    @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
      margin-top:30px;
    }
    @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
      margin-top: 15px;
      padding:0px 15px;
    }
    @media screen and (max-width:500px){
      margin-top: 15px;
    }
    .program-table{
      .tr-content{
        border-bottom:1px solid #DADADA;
        @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
          display:flex;
          justify-content: center;
        }
        @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
          display:flex;
          justify-content: center;
        }
        &:last-child{
          border-bottom:transparent;
        }
      }     
    }
    @media screen and (max-width:600px){
      margin-bottom: -60px;
    }
  }
  .program{
    .slick-slide{
      color:#DADADA;
      .program-table{
        td{
          border-bottom: inherit;
        }
      }
    }
    .slick-current{
      color:#F142AF;
       .program-table{
        td{
          border-bottom:1px solid #dee2e6!important;
          &.content-noline{
            border-bottom: inherit!important;
            .media{
              .flag{
                width:16px;
                @media screen and (min-width:1024px){
                  margin-bottom:3px;
                }
              }
            }
          }
        }
        tbody{
          border-bottom:5px solid white;
        }
      }
    }
  }
  .program-table{
    tbody{
      border-bottom:5px solid white;
    }
    td{
      min-width: 220px;
      border-top:0;      
      padding-top:15px;
      padding-bottom:5px;  
      @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
        padding-left:0;
        padding-right:0;

      }
      @media screen and (max-width:500px) and (orientation:portrait){
        padding-left:0;
        padding-right:0;
      }
      .clock-box{
        padding-top:10px;
        font-weight: 600;
      }    
    }
  }
  .img-people{
    border-radius: 10px;
    width:80px;
    height: 80px;
  }
  .media-body{
    
    &.no-image{
      padding-left:98px;
      @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
        padding-left:0;
        margin: auto;
        display: flex;
        justify-content: center;
      }
      @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
        padding-left:0;
        margin: auto;
        display: flex;
        justify-content: center;
      }
      @media screen and (max-width:500px){
        padding-left:0;
        margin: auto;
        display: flex;
        justify-content: center;
        width: 85vw;
      }
    }
    .details{
      @media screen and (max-width:500px){
        width: 200px;
      }
    }
    h5{
      position: relative;
      display: flex;
      min-height: 80px;
      align-items: center;
      @media screen and (min-width:1200px){
        width: 500px;
      }
      @media screen and (min-width:500px) and (max-width:1200px){
        width: 450px;
      }
      
      p{
        font-size: 17px;
        margin-bottom:0;
        b,strong{
          font-family: "Barlow-bold";
        }
      }
    }
       
    p{        
      b,strong{
        font-family: "Barlow-bold";
      }
    }
  
  }
  .tarifas-table{
    max-width: 900px;
    table{
      border:3px solid white;
    }
    th{
      color:#001D85;
      font-family: "Barlow-bold";
      font-weight: 600;
      font-size: 1.2rem;
    }
    td{
      color:#001D85;
      font-family: "Barlow";  
      height:60px;    
      font-weight: 600;
    }
  }
  .steps{
    @media screen and (min-width:501px) and (max-width:900px) and (orientation:landscape){

    }
    svg{
      background-color: #DADADA;
      color:#DADADA;
      border-radius: 10px 0px 10px 0px;
      width:27px;
      height:27px;
      position: relative;
      top:5px;     
      left: -5px; 
      margin-right:0px!important;
    }
    color:#DADADA;
    font-weight: 600;
    &.active{
      color:#001D85;
      svg{
        background-color: #4FC5E9;
        color:#001D85;
      }      
      &.setted{
        color:#DADADA;
         svg{
            background-color: #DADADA;
            color:white;
          }    
      }      
    }
  }
  .steps-checkbox{
    
    &.steps-no-click{
      pointer-events: none;
    }
    .custom-control-inline{
      margin-right:2rem;
    }
    .custom-checkbox,.custom-radio{
      &.png-img{
        label{
          img{
            filter:grayscale(1);
            opacity: 0.1;
            width:30px;
          }
        }
       .custom-control-input{
          &:checked ~ .custom-control-label{
            img{
            filter:grayscale(0);
            opacity: 1;
          }
          }
       }
      }
      .custom-control-label{
        padding-left:10px;
        color:#DADADA;
        &:before{
          border:inherit;
          background-color: #DADADA;
          width: 27px;
          height: 27px;
          border-radius: 10px 0px 10px 0px;    
          margin-top:-3px;      
        }
      }
      .custom-control-input{        
        &:checked ~ .custom-control-label{
          color:#001D85;                  
          &:after{
            background-image:url("data:image/svg+xml,%3csvg xmlns='http://www.w3.org/2000/svg' width='8' height='8' viewBox='0 0 8 8'%3e%3cpath fill='%23001D85' d='M6.564.75l-3.59 3.612-1.538-1.55L0 4.26l2.974 2.99L8 2.193z'/%3e%3c/svg%3e");
            background-size:13px;
            margin-top:3px;
            margin-left:5px;
          }
          &:before{
            background-color:#4FC5E9;
          }
        }
      }
    }  
    &.radios{
      .custom-control-label{
        &::after{
          background-color: transparent!important;
          background-size: 14px!important;
          margin-top: -7px!important;
          margin-left: -5px!important;
          width: 20px!important;
          height: 20px!important;
        }
      }
    }  
  }
  .no-border-table{
    border:5px solid white;
    max-width: 1075px;
    thead{
        th{
          border-bottom-width:0px;
          border-bottom: 0px!important;
          padding-bottom: 50px;
        }
    }
    tr{
      border:0;
      height:40px;
      &:last-child{
        border-bottom: 0;
      }
      th{
        color:#001D85;
        font-family: "Barlow-bold";
        font-size: 22px;       
          &:first-child{
          padding-left:0px;
          border:0;
          @media screen and (min-width:600px){
            width:400px;
            font-size: 25px;
          }
      } 
      }      
      b{
        font-family: "Barlow-bold";
        font-size: 18px;
        color:#001D85;
        padding-left:10px;  
        margin-bottom:10px;
        &:first-child{
          padding-left:0px;
        }
      }
      p{
        font-family: "Barlow";
      }
      .highlight-th{
        padding:0px;
        background-color: transparent;
        border:2px solid white;
        width:120px;
        .rounded-highlight{
          background-color:#4FC5E9;
          color:#001D85;
          border-radius: 50px 0px 50px 0px;
          text-align: center;
          padding:20px 15px;
          width:150px;
          border:2px solid white;
          border-right:10px solid white;
          line-height: 22px;
          text-transform: capitalize;
          font-weight: 400;
          margin: auto;
        }
      }
    }
    td{
      color:#001D85;
      font-family: "Barlow";  
      border-top:0;    
      font-weight: 600;
      &:first-child{
        padding-left:0px;
        border-left:0;
      }
      &:last-child{
        border-right:0;
      }
      svg{
        font-size: 55px;
        text-align: center;
        display:block!important;
        margin:auto;
        color: #4FC5E9;
      }
    }
  }
  .tagsEvents{
    background-color: transparent!important;
    pointer-events: none;
    &:hover,&:active,&:focus{
      outline: transparent!important;
      box-shadow: inherit!important;
      background-color: transparent!important;
    }
    &::placeholder{
      color: transparent;
    }
    .b-form-tags-input{
     &::placeholder{
      color: transparent;
    } 
    }
    .badge-info{
      background-color: #DADADA;
      color:#A5A5A5;
      border-radius: 8px 2px;
      pointer-events: all!important;
      span{
        padding-left:5px; 
        position: relative;  
        bottom: 1px;
        order:2;     
        -webkit-order:2;
        font-family: 'Barlow';
        font-weight: 600;
      }
      .close{
        order: 1;
        -webkit-order: 1;
        font-size: 37px;
        position: relative;
        top: 5px;
        margin-top: -10px;
      }
    }
  }
  .calendar-slide{
    min-width:130px!important;
    @media screen and (min-width:767px) and (max-width:769px) {
      font-size: 12px;
    }
    @media screen and (min-width:600px) and (max-width:900px) and (orientation:landscape){
      min-width:170px!important;
      font-size: 12px;
    }
    @media screen and (min-width:1023px) and (max-width:1025px) and (orientation:landscape){
      b{
        font-size:13px!important;
      }
    }
  }

.facturacion{
  @media screen and (max-width:500px){
    margin:0;
    padding:0;
  }
  @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
      .order{
        min-width:500px;
      }
    }
  .order{
    @media screen and (max-width:500px){
      margin: auto;
      text-align: center;
      display: flex;
      justify-content: center;
      margin-bottom:30px;
      .steps-checkbox{
        margin-left: 50px;       
      }
    }

    @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
      .order{
        width:600px;
        margin:auto;
        display:block;
        text-align: center;
          .steps-checkbox{
            margin-left:25px;
          }
        }
    }
    @media screen and (min-width:800px) and (max-width:900px) and (orientation:landscape){
      .order{
        width:500px;
      }
    }   
    @media screen and (min-width:500px) and (max-width:800px) and (orientation:landscape){
          .order{
            padding:15px 0px;
            .steps-checkbox{
              margin:auto;
            }
          }
    }
  }
}

.message-dom{
  @media screen and (min-width:800px) and (max-width:900px) and (orientation:landscape){
    height:118px;
  }
}

.responsable-pago{
  @media screen and (max-width:500px){
    margin:0;
    padding:0;
  }
}
.socials-find{
  .justify-content-start{
    @media screen and (max-width:500px) and (orientation:portrait){
      flex-flow: wrap;
      margin-left:30px;
      .png-img{
        width:172px;
        display:flex;
        padding-bottom:20px;
      }
    }
    @media screen and (max-width:390px){
      flex-flow: wrap;
      margin-left:30px;
      .png-img{
        width:140px;
        display:flex;
        padding-bottom:20px;
      }
    }
    @media screen and (max-width:320px){
      .png-img{
        width:125px;
      }
    }
    @media screen and (min-width:500px) and (max-width:800px) and (orientation:landscape){
       flex-flow: wrap;
        margin-left:10px;
        .custom-control-label{
          padding-right:10px;
        }
        .png-img{
          width:140px;
          display:flex;
          padding-bottom:20px;
        }
    }
    @media screen and (min-width:500px) and (max-width:800px) and (orientation:landscape){
       flex-flow: wrap;
        margin-left:100px;
        .custom-control-label{
          padding-right:10px;
        }
        .png-img{
          width:140px;
          display:flex;
          padding-bottom:20px;
        }
    }
  }
}
.desktop-table{
  margin-bottom:-70px;
  margin-left:0px!important;
  @media screen and (min-width:1022px) and (max-width:1025px) and (orientation:landscape){
    margin-bottom: -95px;
  }
  @media screen and (min-width:767px) and (max-width:769px) and (orientation:portrait){
    margin-bottom:-90px;
  }
  @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
    margin-left: 0px!important;
    margin-right: 0px!important;
    margin-bottom:-90px;
  }
  .slick-slide{
    opacity: 0;
    transition: .3s all;
    &.slick-current{
      opacity: 1;
    }
  }

}
.link-refer{
  @media screen and (min-width:1026px) {    
    position: relative;
    left: 0px;
    width: 8px;      
  }
  @media screen and (min-width:1023px) and (max-width:1025px) and (orientation:landscape){    
    .content-flags{
      position: absolute;
      left: -20px;
      top: 40px;
    }
  }
  @media screen and (min-width:500px) and (max-width:900px) and (orientation:landscape){
    align-self: normal!important;
    margin-top: 0px;
    .content-flags{
      position: absolute;
      left: -20px;
      top: 40px;
    }
  }
  @media screen and (max-width:500px) {
    .content-flags{
      width:17px;
    }
  }
}

.eventDay{
  height:0;
  visibility: hidden;  
  transition: opacity 0.3s, height 0.3s 0.1s cubic-bezier(1.0, 0.5, 0.8, 1.0);
  opacity: 0;
  &.showingEvent{
    opacity: 1;
    height:auto;
    visibility:visible;
  }
}
.dropdown-item.disabled{
  color: gray !important;
}
.nav-link.disabled{
  color: gray !important;
}
</style>
