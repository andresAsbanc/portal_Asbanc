<template>
    <div>
        <div class="bg-blue-gradient">
            <b-container>
                <h1 class="title">Sistema Nacional de Inclusión Financiera</h1>
                <!-- <div class="banked-clients card-deck"> -->
                <div id="inclusion-financiera-slider" class="dots-rounded">
                    <VueSlickCarousel  v-bind="settings">
                        <b-card class="card-styling user" no-body>
                            <b-row class="h-100">
                                <b-col sm="6" lg="12">
                                    <b-card-img src="/images/IncF-1.png" class="rounded-0"></b-card-img>
                                </b-col>
                                <b-col sm="6" lg="12">
                                    <b-card-body class="h-100">
                                        <h3>¿Qué incluye el Sistema Nacional de Cuentas Nacionales de Inclusión Financiera?</h3>
                                        <b-card-text>
                                        {{ 'Reporta indicadores de Inclusión Financiera, Salud Financiera y Contribución al desarrollo del país. Conoce más aquí.' | truncate(100) }}
                                        </b-card-text>
                                        <NuxtLink to="/inclusion-financiera/que-incluye" class="btn rounded-pill">Ver más</NuxtLink>
                                    </b-card-body>
                                </b-col>
                            </b-row>
                        </b-card> 
                        <b-card class="card-styling user" no-body>
                            <b-row class="h-100">
                                <b-col sm="6" lg="12">
                                    <b-card-img src="/images/IncF-2.png" class="rounded-0"></b-card-img>
                                </b-col>
                                <b-col sm="6" lg="12">
                                    <b-card-body class="h-100">
                                        <h3>Explora los datos</h3>
                                        <b-card-text>
                                            Consulte los datos de esta iniciativa en base a los indicadores establecidos. Explóralos aquí.
                                        </b-card-text>
                                        <NuxtLink to="/inclusion-financiera/explore-datos-v2" class="btn rounded-pill">Ver más</NuxtLink>
                                        <NuxtLink v-show="false"  to="/inclusion-financiera/share?ind=14&dim=7&freq=1&f1=0&f2=0&chartType=map&year=2022&fType=1" class="btn rounded-pill btn-yellow">
                                            Grafico
                                        </NuxtLink>
                                    </b-card-body>
                                </b-col>
                            </b-row>
                        </b-card>
                    </VueSlickCarousel>                       
                </div>
            </b-container>
        </div>
    </div>
</template>
<style lang="scss">
    .title {
        // font-size: 30px;
        @media screen and (min-width:601px)  and (max-width:900px) {
            font-size: 20px;
        }
    }
    .card.card-styling.user {
        text-align: center;
        max-width: 100%;
        height: 100%;
        .card-body {
            display: flex;
            flex-direction: column;
        }
        h3 {
            font-size: 1rem;
            font-family: 'Roboto-flex';
            font-weight: 700;
        }
        p {
            font-size: .8rem;
            margin-bottom: 1.5rem;
            font-family: 'Roboto-flex';
            font-weight: 400;
        }
        @media screen and (max-width:900px) {
            max-width: 552px !important;
            margin-left: 0 !important;
        }
    }
</style>
<script>
    export default {
        data() {
            return {
                settings: {
                    slidesToShow: 2,
                    swipe: false,
                    arrows: false,
                    responsive: [
                        {
                            breakpoint: 900,
                            settings: {
                                slidesToShow: 1,
                                swipe: true,
                                dots: true
                            }
                        }
                    ]
                }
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
    }
</script>