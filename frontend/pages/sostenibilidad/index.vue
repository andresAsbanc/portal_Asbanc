<template>
    <div>
        <div class="bg-blue-gradient">
            <b-container style="max-width: 900px;">
                <h1 class="title">sostenibilidad</h1>
                <!-- <b-row>
                    <b-col cols="12"> -->
                        <!-- <b-row>
                            <b-col lg="8">
                                <h1 class="title">Sistema Nacional de Inclusión Financiera (CNIF)</h1>
                            </b-col>
                            <b-col lg="4" class="d-none d-lg-block">
                                <h1 class="title">Finanzas Sostenibles</h1>
                            </b-col>
                        </b-row> -->
                        <div class="dropdown-zone stadistic-zone">
                            <b-dropdown id="dropdown-asosiacion" :text="tabIndex == 0 ? 'Inclusión Financiera': tabIndex == 1 ? 'Finanzas Sostenibles' : 'Inclusión Financiera' "  class="selector-mobile mx-auto with-line white">
                                <b-dropdown-item v-show="tabIndex != 0" @click="tabIndex = 0">Inclusión Financiera</b-dropdown-item>
                                <b-dropdown-item v-show="tabIndex != 1" @click="tabIndex = 1">Finanzas Sostenibles</b-dropdown-item>            
                            </b-dropdown>
                        </div>
                        <b-tabs content-class="mt-sm-2 mt-lg-1 mb-1 pt-lg-3 tab-global" class="white-text" justified v-model="tabIndex">
                            <b-tab title="Inclusión Financiera" active>
                                <div class="inclusion-financiera-slider dots-rounded">
                                    <VueSlickCarousel  v-bind="settings">
                                        <b-card class="card-styling inclusion no-shadow" no-body>
                                            <b-row class="h-100">
                                                <b-col sm="6" md="12">
                                                    <b-card-img src="/images/IncF-1.png" class="rounded-0"></b-card-img>
                                                </b-col>
                                                <b-col sm="6" md="12">
                                                    <b-card-body class="h-100">
                                                        <h3 class="mx-auto">¿Qué incluye el Sistema Nacional de Cuentas Nacionales de Inclusión Financiera (CNIF)?</h3>
                                                        <b-card-text>
                                                        {{ 'Reporta indicadores de Inclusión Financiera, Salud Financiera y Contribución al desarrollo del país. Conoce más aquí.' | truncate(125) }}
                                                        </b-card-text>
                                                        <NuxtLink to="/sostenibilidad/inclusion-financiera" class="btn rounded-pill">Ver más</NuxtLink>
                                                    </b-card-body>
                                                </b-col>
                                            </b-row>
                                        </b-card> 
                                        <b-card class="card-styling inclusion no-shadow" no-body>
                                            <b-row class="h-100">
                                                <b-col sm="6" md="12">
                                                    <b-card-img src="/images/IncF-2.png" class="rounded-0"></b-card-img>
                                                </b-col>
                                                <b-col sm="6" md="12">
                                                    <b-card-body class="h-100">
                                                        <h3 class="mx-auto">Explora los datos</h3>
                                                        <b-card-text>
                                                            Consulta los datos de esta iniciativa en base a los indicadores establecidos. Explóralos aquí.
                                                        </b-card-text>
                                                        <NuxtLink to="/sostenibilidad/inclusion-financiera/explorador" class="btn rounded-pill">Ver más</NuxtLink>
                                                        <NuxtLink v-show="false"  to="/sostenibilidad/inclusion-financiera/compartir?ind=14&dim=7&freq=1&f1=0&f2=0&chartType=map&year=2022&fType=1" class="btn rounded-pill btn-yellow">
                                                            Grafico
                                                        </NuxtLink>
                                                    </b-card-body>
                                                </b-col>
                                            </b-row>
                                        </b-card>
                                    </VueSlickCarousel>                       
                                </div>
                            </b-tab>
                            <b-tab title="Finanzas Sostenibles">
                                <div class="inclusion-financiera-slider dots-rounded">
                                    <VueSlickCarousel  v-bind="settings2">
                                        <b-card class="card-styling inclusion no-shadow" no-body>
                                            <b-row class="h-100">
                                                <b-col md="7">
                                                    <b-card-body class="h-100 text-left">
                                                        <h3 class="text-left" id="titleRepositorio">Repositorio de Finanzas Sostenibles</h3>
                                                        <b-card-text class="mb-0">
                                                            <p>La Asociación de Bancos del Perú pone a su disposición el Repositorio de Finanzas Sostenibles. Un espacio digital diseñado para centralizar y compartir información relevante sobre sostenibilidad en el ámbito de los factores ambientales, sociales y de gobernanza (ASG). El espacio virtual es de acceso público y gratuito. Como parte de la documentación se pueden encontrar libros, revistas, documentos de investigación, videos ilustrativos y publicaciones de diversas fuentes, con el objetivo de fomentar el conocimiento y la adopción de prácticas sostenibles en el sector financiero. </p>
                                                            <p>
                                                            <ul>
                                                                <li>Publicaciones académicas</li>
                                                                <li>Publicaciones audiovisuales</li>
                                                                <li>Revistas, boletines</li>
                                                                <li>Otros</li>
                                                            </ul>
                                                            </p>
                                                            <div class="d-flex mt-2 repository-buttons">
                                                                <a :href="repositorioUrl" target="_blank" class="btn rounded-pill btn-pink">Consulta</a>
                                                                <a :href="repositorioUrlRegistro" target="_blank" class="btn rounded-pill btn-yellow">¡Publica!</a>
                                                            </div>
                                                        </b-card-text>
                                                    </b-card-body>
                                                </b-col>
                                                <b-col md="5">
                                                    <b-card-img src="/images/imagen_repositorio_asg.jpg" class="rounded-0 h-100"></b-card-img>
                                                </b-col>
                                            </b-row>
                                        </b-card>
                                    </VueSlickCarousel>
                                </div>
                            </b-tab>
                        </b-tabs>
                        <!-- <div class="banked-clients card-deck"> -->
                        
                    <!-- </b-col>
                    <b-col lg="4" class="mt-5 mt-lg-0" v-if="mdScreen">
                        <h1 class="title">Finanzas Sostenibles</h1>
                        
                    </b-col>
                </b-row> -->
            </b-container>
        </div>
    </div>
</template>
<style lang="scss">
    .repository-buttons {
        gap: 1rem;
        flex-direction: column;
        @media screen and (min-width:900px) {
            flex-direction: row;
        }
    }
    .title {
        // font-size: 30px;
        @media screen and (min-width:601px)  and (max-width:900px) {
            font-size: 20px;
        }
    }
    .card.card-styling.inclusion {
        text-align: center;
        max-width: 100%;
        height: 100%;
        .card-body {
            display: flex;
            flex-direction: column;
            height: 100%;
        }
        .card-img {
            object-fit: contain !important;
        }
        h3 {
            font-size: 1.2rem;
        }
        p {
            margin-bottom: 1.5rem;
        }
        @media screen and (max-width:900px) {
            // max-width: 552px !important;
            margin-left: 0 !important;
        }
    }
    #titleRepositorio {
        @media screen and (min-width:601px) {
            margin-top: 1rem;
        }
    }
</style>
<script>
    export default {
        data() {
            return {
                mdScreen: false,
                tabIndex:0,
                settings: {
                    slidesToShow: 2,
                    swipe: false,
                    arrows: false,
                    responsive: [
                        {
                            breakpoint: 990,
                            settings: {
                                slidesToShow: 1,
                                swipe: true,
                                dots: true
                            }
                        }
                    ]
                },
                settings2: {
                    slidesToShow: 1,
                    swipe: false,
                    arrows: false,
                    // responsive: [
                    //     {
                    //         breakpoint: 990,
                    //         settings: {
                    //             slidesToShow: 1,
                    //             swipe: true,
                    //             dots: true
                    //         }
                    //     }
                    // ]
                },
                repositorioUrl: process.env.URL_REPOSITORIO,
                repositorioUrlRegistro: process.env.URL_REPOSITORIO_REGISTRO
            }
        },
        filters:{
            truncate(value,length){
                length = length || 15;
                if (!value || typeof value !== "string") return "";
                if (value.length <= length) return value;
                return value.substring(0, length) + "...";
            }
        },
        methods: {  
            screenLtMd() {
                const width = window.innerWidth;
                const style = getComputedStyle(document.body);
                const lg = style.getPropertyValue("--breakpoint-lg").replace("px", "");

                this.mdScreen = width < lg
            }
        },
        created() {
            if(process.browser) {
                window.addEventListener('resize', this.screenLtMd);
            }
        },

        beforeDestroy() { 
            if(process.browser) {
                window.removeEventListener('resize', this.screenLtMd); 
            }
        },
    }
</script>