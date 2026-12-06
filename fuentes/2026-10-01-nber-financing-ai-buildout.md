---
type: source
source_type: paper
url: https://www.nber.org/system/files/working_papers/w35865/w35865.pdf
title: "Financing the AI Buildout"
author: Van Nieuwerburgh, Stijn
published_date: 2026-10
fetched_at: 2026-12-06T10:32:10+00:00
fetcher: markitdown
---

NBER WORKING PAPER SERIES
FINANCING THE AI BUILDOUT
Stijn Van Nieuwerburgh
Working Paper 35865
http://www.nber.org/papers/w35865
NATIONAL BUREAU OF ECONOMIC RESEARCH
1050 Massachusetts Avenue
Cambridge, MA 02138
October 2026
I thank Ziyi Qiu, Zijin Su, and Roman Annan for research assistance. I thank Markus Brunnermeier
and the participants of a March 2026 Markus Academy webinar, Columbia Business School
finance, USI Lugano real estate conference, and Brookings' Fall 2026 BPEA workshop for
comments. This paper is forthcoming in the Fall 2026 issue of the Brookings Papers of Economic
Activity. The views expressed herein are those of the author and do not necessarily reflect the views
of the National Bureau of Economic Research.
NBER working papers are circulated for discussion and comment purposes. They have not been
peer-reviewed or been subject to the review by the NBER Board of Directors that accompanies
official NBER publications.
© 2026 by Stijn Van Nieuwerburgh. All rights reserved. Short sections of text, not to exceed two
paragraphs, may be quoted without explicit permission provided that full credit, including ©
notice, is given to the source.

Financing the AI Buildout
Stijn Van Nieuwerburgh
NBER Working Paper No. 35865
October 2026
JEL No. E01, E22, G1, G31, R33
ABSTRACT
Artificial intelligence is driving a large expansion in data center capacity, power infrastructure, and
specialized computing equipment. We estimate that a 1 GW AI campus costs about $41 billion. A
188 GW U.S. buildout completed by 2032 would require total investment of nearly$9 trillion and
amount to annual investment of 3.2 percent of GDP over 2025–2032. As hyperscaler capital
expenditures outgrow internal cash flow, financing is shifting toward leases, joint ventures, project
debt, private credit, securitization, and special-purpose vehicles. These structures expand funding
capacity but also raise asset-level leverage, obscure contingent obligations, and expose investors to
tenant concentration, technological obsolescence, execution delays, and uncertain residual values.
Stijn Van Nieuwerburgh
Columbia University
Graduate School of Business
Department of Finance
and NBER
svnieuwe@gsb.columbia.edu

STIJNVANNIEUWERBURGH
ColumbiaBusinessSchool
Financing the AI Buildout
Draft:October2,2026
ABSTRACT Artificialintelligenceisdrivingalargeexpansionindata
centercapacity,powerinfrastructure,andspecializedcomputingequipment.
Weestimatethata1GWAIcampuscostsabout$41billion.A188GW
U.S.buildoutcompletedby2032wouldrequiretotalinvestmentofnearly
$9trillionandamounttoannualinvestmentof3.2percentofGDPover
2025–2032.Ashyperscalercapitalexpendituresoutgrowinternalcashflow,
financing is shifting toward leases, joint ventures, project debt, private
credit,securitization,andspecial-purposevehicles.Thesestructuresexpand
funding capacity but also raise asset-level leverage, obscure contingent
obligations, and expose investors to tenant concentration, technological
obsolescence,executiondelays,anduncertainresidualvalues.
I. Introduction
Artificialintelligenceisoftendescribedasanintangiblerevolution.Thenear-term
economicfootprintofAI,however,isstrikinglyphysical.Traininganddeploying
frontiermodelsrequireslargequantitiesofspecializedchips,electricity,cooling,
networkequipment,andpurpose-builtdatacentercapacity.ThecurrentAIboomis
thereforenotonlyasoftwarestory;itisalsoalarge-scaleinfrastructureinvestment
cycle.
ThisphysicaldimensionmattersbecauseAIworkloadsarechangingboththe
scaleandcompositionofdigitalcapital.ModernAIcampusesoperateatfarhigher
powerdensitiesthantraditionaldatacentersandrequiretighterintegrationamong
computinghardware,buildings,coolingsystems,andpowerinfrastructure.Many
existingfacilitiescannotaccommodatethesedemandswithoutextensiveretrofits.
Accesstoreliablepower,transmissioncapacity,andsuitablesiteshasconsequently
becomeasimportanttotheexpansionofAIasadvancesinmodelsandchips.
The required investment is enormous. A representative 200 MW AI training
campuscostsroughly$8.2billion,withabouttwo-thirdsdevotedtoITequipment
andone-thirdtorealestateandassociatedpowerinfrastructure.Weestimatethat
188GWofnewcapacitywillbecompletedduring2025–2032,withafurther115
GWcompletedafter2032.Thispipelinegeneratesapproximately$9.0trillionin
investmentduring2025–2032,averaging3.22percentofGDPperyear.Relativeto
theeconomy,theprojectedbuildoutwouldexceedthemajorU.S.canal,railroad,

BrookingsPapersonEconomicActivity 2
electrification, highway, and telecommunications investment booms. At high
utilization,thenewcapacitycompletedby2032wouldconsumeroughlyasmuch
electricityannuallyastheentireU.S.residentialsectordoestoday(1,515TWhin
2025).
Financingthisinvestmentincreasinglyrequiresmorethantheinternalcashflows
ofthefirmsdemandingthecompute.AggregatecapitalexpendituresbyOracle,
Microsoft,Amazon,Meta,andAlphabetrosefromabout$97billionin2020to
morethan$400billionin2025andareprojectedtoexceed$800billionin2026,
surpassing their combined operating cash flow for the first time. Hyperscalers
thereforeincreasinglycombinedirectownershipwithleases,jointventures,project
finance,privatecredit,andstructured-financevehicles.
This shift expands financing capacity by separating the users of compute
fromtheownersoftheunderlyingassets.Datacenterdevelopers,infrastructure
funds, REITs, and private equity investors provide equity capital, while banks,
private credit funds, and securitization vehicles supply debt. The same logic
is beginning to extend from buildings and power infrastructure to GPUs and
otherITequipment.Investment-gradehyperscalertenantsmakethesestructures
financeablebysupportinglong-durationcontractualcashflows,whilefrontierAI
firmseffectivelyaccessinfrastructurethroughthehyperscalers’balancesheetsand
creditworthiness.
Thesearrangementstransformratherthaneliminaterisk.Movingassetsinto
separately financed vehicles can raise leverage on the underlying infrastructure
evenwhenreportedhyperscalerleverageremainslow.Long-durationdebtisthen
supportedbycashflowsandcollateralvaluesthatdependonuncertainAIdemand,
rapidtechnologicalchange,timelyaccesstopowerandhardware,andthecontinued
credit quality of a small number of tenants. The resulting capital structure can
thereforemakeexposuresmorelayered,correlated,anddifficulttoobserve.
Thepapercombinesthreeelements.First,itquantifiesthephysicalandfinancial
scale of the AI infrastructure buildout and compares it with earlier U.S. infras-
tructure booms. Second, it describes the emerging capital stack, including the
growingrolesofthird-partyownership,leases,projectfinance,privatecredit,and
structured-finance vehicles, and uses Meta’s Hyperion transaction to illustrate
these arrangements in detail. Third, it analyzes how this financial architecture
allocatesandpotentiallyamplifiestechnological,operating,anddemandrisk,with
particularattentiontoasset-levelleverage,contingentobligations,andthevisibility
ofexposuresoutsidehyperscalerbalancesheets.
Thispaperconnectstoseveralstrandsoftheexistingliterature.First,itrelates
toworkongeneral-purposetechnologiesandlarge-scaleinfrastructureinvestment,
whichemphasizesthecomplementaryphysicalcapitalrequiredfornewtechnologies
to generate productivity gains (Jovanovic and Rousseau, 2005; Fernald, 1999;
Acemoglu, 2025; Baily et al., 2025). Recent work on the AI investment race
similarlyhighlightshowcompetitionforfuturerentscangenerateexceptionally
large investment responses under substantial uncertainty (Rungcharoenkitkul,

3 VANNIEUWERBURGH
2026). Second, the paper contributes to the literature on corporate finance and
securitization, which studies how financial structures can expand investment
capacity while reshaping incentives and the allocation of risk (DeMarzo, 2005;
Covaletal.,2009).Inthisrespect,itisalsorelatedtorecentanalysisofthefinancing
structuresandpotentialvulnerabilitiessurroundingdatacenterdevelopment(Arun,
2025;GeteandMercader,2026).Finally,thepaperconnectstotheliteratureon
intangiblecapital(HaskelandWestlake,2017;Crouzetetal.,2022;Eisfeldtetal.,
2023)andthedataeconomy(FarboodiandVeldkamp,2026;ChungandVeldkamp,
2024;JonesandTonetti,2020),whichemphasizestheroleofdataasaninputinto
modernproductionandtheinteractionbetweenintangibleassetsandthetangible
capitalrequiredtoprocessandscalethem.TheAIinfrastructurebuildoutprovides
anovelsettinginwhichthesetechnological,physical,andfinancialforcesinteract
atunusuallylargescale.
Thepaperproceedsasfollows.SectionIIdescribesthescale,physicalrequire-
ments,andeconomiccharacteristicsofAIinfrastructure.SectionIIIexamineshow
this infrastructure is owned and financed, with particular emphasis on external
capital and the evolving capital stack. Section IV illustrates this financial archi-
tecturethroughtheHyperiontransactionandshowshowproject-levelstructures
allocateownership,leverage,andrisk.SectionVanalyzesthemaintechnological,
operating,andfinancialvulnerabilitiesandrelatesthemtoearlierinfrastructurecy-
cles.SectionVIconcludesbyoutliningtheprincipalpolicyandresearchquestions
raisedbytheAIbuildout.Fourappendicesdetailthecalculations.
II. AIasaPhysicalCapitalBoom
The rapid progress in artificial intelligence is often described as a software
revolution.Ineconomicterms,however,thecurrentphaseofAIdevelopmentis
better understood as a large-scale investment cycle in physical capital. Training
anddeployingmodernAIsystemsrequiresvastquantitiesofspecializedhardware,
electricity,andpurpose-builtfacilities.Asaresult,theexpansionofAIistightly
linkedtotheconstructionofanewlayerofindustrialinfrastructure.
AtthecenteroftheAIbuildoutaredatacentersdesignedforhigh-performance
computing.Unlikeearlierfacilitiesoptimizedforstorage,webhosting,andenter-
priseapplications,modernAIcampusesconcentratelargenumbersofGPUsand
high-speedinterconnectsinasinglelocation.Thissharplyraisesrack-levelpower
densityandrequiresmoredemandingelectricalandcoolingsystems.Whereastra-
ditionalCPU-basedracksoftenconsumed5–10kilowatts(kW),currentrack-scale
AIsystemscandrawwellabove100kWandincreasinglyrelyondirect-to-chip
liquidcooling.
Thesedemandsbecomesubstantialatthecampuslevel.Afacilitydrawing200
megawatts (MW) of total power supports approximately 166.7 MW of critical
IT capacity at a power usage effectiveness ratio of 1.2. At roughly 142 kW per

BrookingsPapersonEconomicActivity 4
NVIDIA GB300 NVL72 rack, this corresponds to approximately 1,170 high-
density AI racks operating simultaneously. A continuous 200 MW load would
consumeaboutasmuchelectricityannuallyas170,000averageU.S.households.
Thishighlyconcentrated,nearlycontinuousdemandrequiresdedicatedsubstations,
high-voltageconnections,andsignificantgrid-interconnectioninvestment.
The associated capital requirements are correspondingly large. We estimate
approximately$11millionperMWfortherealestateasset(includingspecialized
cooling and backup power generation equipment), $2 million per MW for the
power infrastructure, and $28 million per MW for the integrated GPU racks
(at $4 million per rack), external networking fabric, shared storage, and system
integration.AppendixAprovidestheunderlyingassumptionsandcostbreakdown.
Takentogether,theseestimatesimplyaninitialcapitalcostofapproximately$41
millionperMWor$8.2billionfora200MWAItrainingcampusin2025.About
one-thirdofthiscostreflectsthefacilityandpowerinfrastructure,whileroughly
two-thirdsconsistsofcomputehardwareandrelatedITsystems.
Aggregating across projects, the scale of the data center buildout becomes
enormous.Recentworkhasbeguntoconstructcomprehensivemeasuresofdata
center investment using project-level information; Brandsaas et al. (2025), for
example, use data on planned and ongoing developments to nowcast aggregate
investment.UsingCleanviewproject-leveldataaccessedonSeptember12,2026,
we estimate approximately 63 GW of operating U.S. data center capacity and
a development pipeline of approximately 494 GW, comprising 47 GW under
constructionand447GWplanned.Thelatterisnotacompletionforecast:projects
maybedelayed,reducedinscale,ornevercompleted.1
To translate the announced pipeline into a more realistic completed capacity
scenario, we allocate planned capacity among completion by 2032, completion
after2032,andnon-realization,withlowerrealizationratesformoredistantand
lessfullydocumentedprojects.
Ourcentralscenarioimpliesthat188.3GWofadditionalU.S.capacitybecomes
operationalduring2025–32,including22.5GWassociatedwithprojectsalready
operationalin2025or2026.Afurther114.9GWiscompletedafter2032,while
213.5 GW is never completed.2 This is a scenario rather than a forecast and is
particularlysensitivetolarge,multiphaseprojectsandprojectswithoutreported
completiondates.
To estimate annual investment, we apply the benchmark of $41 million per
MW, allow costs to grow by 4 percent annually across completion cohorts, and
allocateprojectcostsacrossthecompletionyearandtheprecedingthreeyears.The
resulting$8.973trillionrepresentsinvestmentincurredduring2025–32,including
1AppendixBdescribesthetreatmentofcanceledprojects,missingcapacityandcompletionyears,
andtherealizationassumptionsappliedtoplannedprojectsandprojectsunderconstruction.
2Ourimpliedcancellationrateis32.6%ofprojects,exactlyinlinewithBrandsaasetal.(2025)’s
33%numberbasedonhistoricalcancellationratesfromDodgeConstructionNetworkdata.Our
capacity-weightedcancellationrateis43.2%,incorporatingbothcancellationanddownsizing.

5 VANNIEUWERBURGH
pre-completionspendingonprojectsthatbecomeoperationalafter2032.Assuming
nominalGDPalsogrowsby4percentannually,investmentaverages3.22percent
ofGDP peryearandrepresents 3.17percentof cumulative GDPover 2025–32.
IfnominalGDPgrowsby6percentannuallyoverthisperiodinstead,potentially
reflecting AI-driven productivity gains, investment represents 2.95 percent of
cumulativeGDP.
Table1placesthisestimateinhistoricalperspective:itexceedsthecorresponding
investmentsharesassociatedwiththecanal,railroad,electrification,highway,and
telecommunicationsandfiberbooms.Othersourceslikewiseprojectamulti-trillion-
dollarAIinfrastructurebuildout(McKinsey&Company,2025;MorganStanley
Research,2025;Moody’sRatings,2026b).
Table1.SelectedU.S.Capital-ExpenditureBooms
Episode Period Size(%ofGDP)
Canals 1836–1841 0.66
Railroads 1870–1890 2.24
Electrification 1905–1925 0.50
Highways 1956–1973 1.13
Telecomandfiber 1996–2003 1.10
AIbuildout 2025–2032 3.22
Notes:SizeisaverageannualcapitalexpenditureasapercentageofGDPovertheindicatedperiod.
AppendixCprovidessourcesandfurtherdetails.
TheAIinfrastructureboomalsoshareskeyfeatureswiththeseearlierepisodes.
Ageneral-purposetechnologyinducescomplementaryinvestmentinalarge-scale
physicalnetwork,whosereturnsdependonuncertainfuturedemandandwhose
financingrequirementsaresubstantial.
Theboomisalreadyvisibleinaggregateactivity.In2025andthefirstquarterof
2026,AIinfrastructureinvestmentcontributedmeaningfullytoU.S.GDPgrowth
(Sotoetal.,2026),illustratingthescaletheexpansionhasalreadyreached.
The physical nature of this investment also reshapes the geography of AI.
Traininglargemodelsinvolvesmassive,batch-stylecomputationsthatarerelatively
insensitivetolatencyandcanthereforebelocatedfarfromendusers.Inference
workloads,bycontrast,oftenrequirefasterresponsetimesandgreaterproximityto
populationcentersandestablishednetworkhubs.
For large AI training facilities, the primary constraint is increasingly access
toreliable,scalable,andinexpensivepower.Gridcapacity,transmissionaccess,
andpermittingcantakeyearstosecure,pushingdevelopmenttowardregionswith
availableenergy,favorableregulation,androomtoexpand.Establishednetwork
hubsneverthelessremainimportantforlatency-sensitiveinference.Stateandlocal
subsidies,oftenprovidedthroughsales-taxexemptionsondatacenterequipment,
alsoinfluencelocationchoice(GarganoandGiacoletti,2025).

BrookingsPapersonEconomicActivity 6
The scale and physical constraints of the AI buildout raise a distinct set of
economicquestions:howthisinfrastructureisfinanced,whoultimatelyownsit,
andwheretheassociatedrisksreside.
III. OwnershipandFinancingofAIInfrastructure
ThescaleoftheAIinfrastructurebuildoutraisesabasicfinancingquestion:who
suppliesthecapitalandwhoultimatelyownstheunderlyingassets?Hyperscalers
and large technology firms remain the principal sources of demand, but they
increasinglyrelyonamixofinternalfunds,leases,jointventures,andthird-party
capital.Asinvestmentneedshaveaccelerated,financingthebuildoutentirelyon
balancesheethasbecomemorecostlyintermsofleverage,liquidity,andstrategic
flexibility.
Figure1showshowquicklythisfinancingconstraintistightening.Aggregate
capitalexpendituresbyOracle,Microsoft,Amazon,Meta,andAlphabetrosefrom
roughly$97billionin2020tomorethan$400billionin2025andareprojected
toexceed$800billionin2026.Oncurrentestimates,capexwillsurpassthefive
firms’combinedoperatingcashflowforthefirsttimein2026.Thefiguretherefore
marksanimportanttransition:internalcashgenerationremainssubstantial,butit
isnolongersufficienttofinancetheprojectedpaceofinvestmentwithoutgreater
relianceonexternalcapitalorfinancingstructuresthatshiftassetsandobligations
awayfromtheoperatingcompanies’balancesheets.
The ability to attract outside capital rests heavily on the credit quality of the
firmscontractingforcapacity.Amazon,Microsoft,Meta,Alphabet,andOracle
are investment-grade borrowers, and long-term agreements with these tenants
can generate predictable cash flows that support real estate, infrastructure, and
project-levelfinancing.FrontierAIfirmssuchasOpenAIandAnthropicgenerally
lackcomparablestandalonecreditprofiles.Theythereforeobtaincomputelargely
throughcontractswithhyperscalers,effectivelyrelyingonthehyperscalers’balance
sheetsandcreditworthiness.
Historically,hyperscalersfinancedmuchoftheirdatacenterinvestmentthrough
retainedearningsandunsecuredcorporatedebt,ownedthefacilitiesdirectly,and
boretheassociatedconstruction,utilization,andresidual-valuerisk.Thatmodel
remainsimportant,especiallyforITequipment,butthemarginalfinancingmodel
is shifting. Specialized data center developers, REITs, infrastructure funds, and
privateequityinvestorsincreasinglybuildoracquirefacilitiesandleasecapacityto
hyperscalersandotherlargeusers.Thesearrangementsallowtechnologyfirmsto
securecapacitywithoutsupplyingalloftheupfrontequityorissuingtheassociated
debtdirectly,whilegivingoutsideinvestorsexposuretolong-duration,contract-
backedcashflows.Datacentershaveconsequentlybecomeamajorinstitutional
realestateandinfrastructureassetclass(GreenStreet,2026).

| 7   |     |     | VANNIEUWERBURGH |     |
| --- | --- | --- | --------------- | --- |
Hyperscaler Capital Expenditures and Operating Cash Flow
120%
| Oracle | Amazon Alphabet | Operating cash flow |     |     |
| ------ | --------------- | ------------------- | --- | --- |
$800.5
| $800 Microsoft | Meta Capex | Capex/OCF |     |     |
| -------------- | ---------- | --------- | --- | --- |
110%
$707.1
| $700 |     |     |     | 100% |
| ---- | --- | --- | --- | ---- |
$603.2
$600
90%
srallod fo snoilliB
FCO/xepaC
| $500 |     | $478.5 |     | 80% |
| ---- | --- | ------ | --- | --- |
$415.8
| $400 |     | $377.9 |     |     |
| ---- | --- | ------ | --- | --- |
70%
|        | $289.9 $288.3 |        |     |     |
| ------ | ------------- | ------ | --- | --- |
| $300   |               |        |     | 60% |
| $252.2 |               | $240.4 |     |     |
$200
|     | $158.3 | $153.8 |     | 50% |
| --- | ------ | ------ | --- | --- |
$130.9
$96.8
| $100    |           |           |           | 40% |
| ------- | --------- | --------- | --------- | --- |
| $0 2020 | 2021 2022 | 2023 2024 | 2025 2026 | 30% |
Year
Figure1.HyperscalerCapitalExpenditures,OperatingCashFlow,andCapexIntensity
Notes:Thefigureplotscapitalexpendituresandoperatingcashflow,inbillionsofdollars,forOracle,
Microsoft,Amazon,Meta,andAlphabetusingtheleftaxis.Theline,plottedagainsttherightaxis,shows
capitalintensity,measuredastheratioofaggregatecapitalexpenditurestoaggregateoperatingcashflow.
Historicalvaluesareconstructedfromcompany10-Kand10-QSECfilingsandmeasurecashcapital
expendituresandGAAPoperatingcashflow.MicrosoftandOracleareconvertedfromfiscal-yearto
calendar-yearvaluesusingquarterlyandyear-to-datefilings.The2026valuescombinereportedresultswith
thelatestcompanyguidanceandWallStreetestimates.Hyperscalercapexincludesnon-AIrelatedcapex
butexcludescapexfordatacentersleasedbythehyperscalers.
Debt financing has expanded alongside this third-party equity. Bank loans,
comprisedofmortgageloansbackedbydatacenterassetsandsyndicatedlinesof
credit,remainimportant,butprivatecreditandstructuredfinancenowprovidea
growingshareofprojectfunding,usuallybackedbylong-termcontractedrevenues.
Financing is also extending beyond buildings and power infrastructure to the
underlying IT equipment. GPUs and related hardware can be financed through
leasesorasset-backedstructures,furtherbroadeningthepoolofexternalcapital
availabletoAIfirmsandhyperscalers.Yetthiscollateraldiffersfromconventional
realestateoraircraft:itseconomiclifeisshorterandrapidtechnologicalchange
createssubstantialobsolescencerisk,makingitsresalevaluelesscertain(Moody’s
Ratings, 2025). More broadly, these arrangements allow the sector to draw on
investorswithdifferentriskappetites,liabilities,andinvestmenthorizons,increasing
theamountofcapitalavailablewhilereducingtheimmediatefundingburdenon
hyperscalerbalancesheets.
Economically, these structures substitute project-level debt and third-party
equity for hyperscaler equity and corporate debt. Yet hyperscalers often remain
central to the financing through leases, capacity commitments, guarantees, and
theirunderlyingcreditquality.Theshiftthereforebroadensfundingcapacitywhile
relocating ownership and leverage, rather than fully transferring the underlying
economicrisk.

BrookingsPapersonEconomicActivity 8
Thescaleofexternalfinancingisalreadysubstantial.MorganStanleyestimates
that more than half of the roughly $2.9 trillion required to meet hyperscalers’
incrementalcomputeneedsover2025–2028willcomefromoutsidecapital(Morgan
Stanley Research, 2025). Across the full investment, it projects an approximate
60–40splitbetweenequityanddebt.Withinthedebtcomponent,privatecredit
accountsforthelargestshare—about$800billion—followedbycorporatedebtof
roughly$200billionandstructuredfinanceofapproximately$150billion.
The aggregate 60–40 equity-debt split, however, can understate leverage at
the asset level. Hyperscalers often direct a large share of their internal capital
towardITequipment,whiledatacentershells,powerinfrastructure,andrelated
realestatearefinancedthroughproject-leveldebt,leases,andotherasset-backed
structures.Movingtheseassetsintoseparatelyfinancedvehiclescanthereforeraise
loan-to-valueanddebt-to-equityratiosontheunderlyinginfrastructure,evenifthe
hyperscalers’ownreportedleverageratiosremainrelativelylow.Theshifttoward
externalfinancingthusexpandsfundingcapacitybutmayalsoincreaseleverage
withinthebroaderAIinfrastructuresystemandmakethatleveragelessvisiblein
operating-companybalancesheets.
Theresultingcapitalstructureseparatestheusersofcomputefromtheownersof
theunderlyingassetsand,increasingly,fromtheinvestorswhoultimatelybearthe
financialrisk.HyperscalersandAIfirmssecurecapacitythroughleases,service
agreements, and joint ventures, while developers, infrastructure funds, private
creditlenders,andstructured-financeinvestorsholddistinctclaimsondatacenters,
powerassets,andITequipment.Thisseparationdrawsdeeperpoolsofcapitalinto
thesector,enablingfasterscaling,butitalsocreatesamorelayeredandpotentially
opaqueallocationofrisk.Thenextsectionexamineswherethoserisksresideand
howtheymaypropagateacrossfirmsandfinancialinstitutions.
IV. FinancialArchitectureandRisk
A useful illustration of this financial architecture is the Hyperion data center
financing. The project involves approximately 2.0 GW of capacity and a total
investment of about $30 billion, making it one of the largest single data center
developmentstodate.3 Metainitiallyownedtheprojectoutrightbutsubsequently
soldan80percentequitystaketoBlueOwlforapproximately$2.5billion.The
resultingjointventure,Beignet,thenraised$27billionofexternaldebtinOctober
2025.ThedebtwasratedA+byStandard&Poor’s,onenotchbelowMeta’sown
corporate credit rating, and represented the largest individual investment-grade
corporatedebtissuanceinU.S.history.
3Thiscorrespondstoabout$15millionperMW,broadlyconsistentwithourestimateof$11
millionperMWforthefacilityplusadditionalpower-infrastructurecosts.ThefigureexcludesIT
equipment,whichMetawillfinanceseparatelyasthetenant.

9 VANNIEUWERBURGH
Thetransactionishighlyleveredattheprojectlevel.Beignetfinancedroughly
$27billionofthe$30billionassetvaluewithdebt,implyingadebt-to-assetratio
ofabout90percent.Thedebtservicecoverageratioisonly1.12×.Thiscontrast
illustrateshowoff-balance-sheetprojectfinancingcansupportmuchhigherleverage
ontheunderlyinginfrastructurethanwouldtypicallyappearonthebalancesheet
ofaninvestment-gradetechnologycompany.4
The financing is organized through a network of bankruptcy-remote special-
purposevehicles,showninFigure2,thatissuedebtbackedbycontractualclaims
onfutureleasepayments.ThisstructureisolatestheprojectfromMeta’sbroader
corporatebalancesheetandenhancescreditorprotection,butitalsomakesultimate
exposuresmoredifficulttotrace.Thecentralcontractualchallengeistoreconcile
lenders’demandforlong-duration,predictablecashflowswithMeta’sdesirefor
flexibilityinarapidlychangingtechnologicalenvironment.
Metaaddressesthistensionthroughasequenceoffivefour-yearleasesbeginning
in 2029 and extending through the bond’s 2049 maturity. At each renewal date,
MetamayterminatetheleaseforsomeoralloftheHyperioncampus.Ifitdoes
so, the affected assets are offered for sale, and Meta must cover any shortfall
between the sale proceeds and a contractually specified minimum value. This
residualvalueguaranteegivesMetaoperationalflexibilitywhilepreservingmuch
of the long-duration credit support that lenders would otherwise obtain from a
conventionallong-termlease.
Theaccountingtreatmentofthesecommitmentscreatesafurtherdistinction
betweenreportedandeconomicleverage.UndercurrentGAAPrules,Metadoes
notrecognizethefutureleaseobligationsnortheresidualvalueguaranteeonits
balancesheetbeforetherelevantleaseorguaranteebecomeseffective,eventhough
oneofthetwocommitmentswillultimatelymaterializeforsure.Meta’sreported
leveragethereforeunderstatestheeconomicobligationsembeddedinthecontract.
Morebroadly,Moody’sestimatesthathyperscalershaveroughly$970billionof
lease commitments, of which about $660 billion relates to future leases not yet
reflectedonbalancesheet(Moody’sRatings,2026a).5,6
4Bycomparison,Meta’sownyear-end2025leverageratiowasapproximately25percentusing
bookequityandjust4percentusingmarketequity.Meta’soperatingcashflowof$130billionisat
least18×its2026debtservice.
5ArecentanalysisbytheWallStreetJournaltallies$2.4trillioninoff-balancesheetliabilitiesfor
thefourlargehyperscalers(Microsoft,Alphabet,Amazon,andMeta):$904billioninfuturelease
commitmentsand$1.52trillioninfuturepurchasecommitments,mostlyofchips.Thiscompares
to$604billioninon-balancesheetobligations:$356billioninlong-termdebtand$248billion
incurrentleaseobligations.Onlyone-fifthofthe$3trillionindatacenter-relatedobligationsare
currentlyrecognizedonthesefourcompanies’balancesheets.
6Tounderstandtheimpactofhyperscaler’sdecisiontoleaseversusowndatacentersontheir
leverageratio,Icomparetheratioofdebttodebtplusthebookvalueofequity(𝐿 )totheratioof
1
debtplusleaseobligationsdividedbydebtplusleaseobligationsplusthebookvalueofequity(𝐿 ).I
2
alsocomparetheratioofdebttoEBITDA(𝐿 )totheratioofdebtplusleaseobligationstoEBITDA
3
(𝐿 ).Tocomputeleaseobligations,Isumcommencedleaseobligationsandfutureuncommenced
4
leaseobligations,whereImultiplythelatterby0.75toapproximateapresentvalue.IuseJune2026

BrookingsPapersonEconomicActivity 10
Figure2.StructureoftheHyperion(Beignet)DataCenterFinancing
Notes:ThefigureillustratestheownershipandfinancingstructureoftheHyperiondatacenterproject.
LaidleyLLCownsthedatacentercampus,whichisfundedbyitssubsidiaryProjectBeignetHoldingsLLC.
ThelatterisownedinJointVenturefor20%byMeta,throughIrisCrossingLLC,andbyBlueOwl,through
BeignetInvestorLLC.LaidleyentersinaPowerPurchaseAgreementwithEntergyLouisiana,whichwill
developthreegas-firedgeneratingunits.Sources:Standard&Poor’spre-salereport,Entergy2025Form
10-K.
Thisoff-balance-sheetstructureisnotcostless.Beignet’sdebtwasissuedata
yield of 6.58%, at least 100 basis points above the rate Meta likely would have
paidoncomparableunsecuredcorporatedebtatthetimeofissuance.Overthelife
of the financing, that spread implies more than $5 billion of additional interest
expenseforBeignet,acostwhichisultimatelyreflectedinMeta’sleasepayments.
ThebenefitisthatMetapreservesbalance-sheetcapacityandavoidsreportingthe
project’sfullcapitalintensityandleveragedirectlyatthecorporatelevel.
TheeconomicrationaleforMetaisthereforenotcheaperfinancing,butpreser-
vation of an asset-light corporate profile. By placing the project in a separately
financedvehicle,Metaavoidsaddingthefullamountoftheassociatedassetsand
debt to its own balance sheet and limits the effect on reported capital intensity,
data.LeavingasideAmazon,whoseleasesincludemanywarehouses,Iaggregateacrosstheother
fourhyperscalers.Theaggregateleverageratioincreasesfrom𝐿 =20%to𝐿 =48%andfrom
1 2
𝐿 =0.7𝑥to𝐿 =2.6𝑥.
3 4

11 VANNIEUWERBURGH
leverage,andcreditmetrics.Forafirmvaluedpartlyonthebasisofhighgrowthand
relativelylowcapitalintensity,thosebenefitsmayoutweighthehigherborrowing
costembeddedinthelease.
Beignetbondholdersreceiveahigherinterestratebecausetheydonothavea
directclaimonMeta’sbalancesheet.Repaymentinsteaddependsoncashflowing
throughtheprojectstructureandonMeta’sleaseandresidual-valueguarantees,
creating additional structural, contractual, liquidity, and enforcement risk. The
bonds’longerdurationandspecializedprivate-placementstructurealsocontribute
totheinterestpremium.
TheHyperiontransactionmaythereforeprovideatemplateforfuturedatacenter
financings.7Itcombinesinvestment-gradetenantcredit,highproject-levelleverage,
bankruptcy-remote entities, lease optionality, and a residual value guarantee to
attractlargeamountsofexternalcapitalwhilepreservingthetenant’sbalance-sheet
flexibility. At the same time, the structure illustrates how financial engineering
canmakeleverageandcontingentobligationslessvisibleanddistributeexposure
across investors whose claims depend on the same underlying tenant and asset
values.
AlthoughtheHyperionfinancingiscontractuallycomplexandcontainnumerous
contingencies,investorsatleastbenefitfromapubliccreditratingandaccompanying
analysisbyaratingagency.However,publiclyrateddebtrepresentsonlyarelatively
small share of datacenter financing; much larger volumes are provided through
syndicatedbankloansandprivate-creditfacilities,forwhichlittleinformationis
publiclyavailable.8
V. RisksintheAIInfrastructureBuildout
ThecentralissueisnotsimplythatAIinfrastructureisexposedtotechnological
and operating risks, but that the sector’s financing structure can transmit and
amplifythoserisks.Long-durationdebtandcontractualclaimsarebeingwritten
againstassetswhoseutilization,technologicalrelevance,andresidualvalueremain
unusuallyuncertain.Theseverityofanyadverseshockwillthereforedependnot
onlyontheunderlyingeconomicsofAIdemand,butalsoonwhereleverageresides
andhowlossesareallocatedacrosstenants,assetowners,andcreditors.
7Indeed,the960MWSopaipilladatacenterprojectinElPaso,TX,ajointventureofMetaand
Blackrock,followsanearlyidenticalstructure.Sopaipillainvestorissued$12.3billioninA+-rated
bondsinJuly2026.
8Theclearestexpressionofthemarketpricingofbalance-sheetopacityappearsintheCDS
market.BetweenNovember21,2025andJuly22,2026,five-yearCDSspreadswidenedforallfive
hyperscalers:Alphabetfrom44.7to57.7bps,Metafrom56.1to80.2bps,Microsoftfrom35.1to
47.7bps,Amazonfrom39.7to59.6bps,andOraclefrom118.8to205.5bps.Thisbroad-based
repricingsuggeststhatcreditinvestorsincreasinglydiscounttheformalinvestment-gradestatusof
thesefirmsbyincorporatingoff-balance-sheetdata-centercommitments,futureleaseobligations,
andrelatedfinancingopacityintorequireddefault-riskcompensation.

BrookingsPapersonEconomicActivity 12
A firstvulnerability is concentrationin tenantsand enddemand. Manylarge
AIcampusesareeffectivelysingle-tenantfacilitieswhosecashflowsdependona
hyperscaler’scontinuedwillingnesstoleaseandusethecapacity.Althoughthese
tenants currently have strong credit profiles, their infrastructure commitments
ultimately depend on the profitability of AI services and on demand from a
relatively small set of model developers and enterprise customers. If compute
demand disappoints, hyperscalers may also protect utilization of their owned
facilities by shifting workloads away from leased capacity, concentrating the
adjustmentonthird-partyassets.
A second vulnerability is technological obsolescence. AI hardware, cooling
systems,andfacilitydesignareevolvingrapidly,socampusesbuiltaroundcurrent
chipgenerationsmaybecomelesscompetitivewellbeforetheirphysicalstructures
wearout.Risingrackdensities,newinterconnectstandards,andchangingcooling
requirementscanrequirecostlyretrofits,whileashifttowardmoreefficientlarge
languagemodels,edgecomputing,orotherdecentralizedformsofinferencecould
reducedemandforlargecentralizedcampuses.Thiscreatesamismatchbetween
the long maturities of infrastructure financing and the potentially much shorter
economiclivesoftheunderlyingassets.
Athirdvulnerabilityliesinexecution.LargeAIcampusesrequiretimelyaccess
toelectricity,transmission,permits,andspecializedhardware,yeteachofthese
inputs is capacity-constrained and often outside the control of developers. Grid
interconnectiondelays,risingpowercosts,localopposition,orshortagesofGPUs,
high-bandwidthmemory,andnetworkingequipmentcanpostponecompletionand
reduceutilization.Becauseadvancedsemiconductorproductionisconcentratedin
asmallnumberoffirmsandlocations,geopoliticaldisruptionscouldamplifythese
bottlenecks.Forinvestors,theresultingriskisnotonlythatprojectcostsescalate,
butthatrevenuebeginslaterorneverreachesthelevelsassumedatunderwriting.
UnderthecentralassumptionsinAppendixD,the2025–2032buildoutrequires
approximately $3.55 trillion in mature annual revenue to earn a 10% unlevered
returnata50%operatingcash-flowmargin.Thisisequivalenttoroughly8.8%
of2032GDP,$5.1perinstalledGB300GPU-houratfullutilization,or$6.4per
billedGPU-hourat80percentutilization.Thelatteriscomparabletofrontier-GPU
rentalpricesattheendofAugust2026.Theunderwritingriskiswhetherdemand
andpricingpowerremainstrongenoughtosustainthesepricesonce188GWof
newdatacentercapacitybecomesoperational.
Theseunderlyingrisksbecomemoreconsequentialbecausetheyarefinanced
with high asset-level leverage and layered contractual claims. Debt service is
fixed,whileprojectrevenuesdependonutilization,leaserenewals,anduncertain
residual values. A relatively modest deterioration in demand, delays, or asset
valuescanthereforeproducemuchlargerlossesforequityholdersandpotentially
impair creditors. The use of SPVs, guarantees, securitization, and originate-to-
distributelendingcanfurtherweakenmonitoringandmakeithardertoidentify

13 VANNIEUWERBURGH
whereexposuresultimatelyreside(DeMarzo,2005;Covaletal.,2009;Geteand
Mercader,2026).
The risks are also linked across the AI value chain. Chip designers, cloud
providers, model developers, data center operators, and infrastructure investors
increasinglydependononeanotherthroughlong-termcontracts,strategicinvest-
ments, and financing arrangements. A shock to one segment—such as weaker
demandfrommodeldevelopersorfinancialstressatamajortenant—cantherefore
propagatetocloudrevenues,leasepayments,assetvalues,andcreditorrecoveries.
Thiscircularitymakesexposuresmorecorrelatedthantheymayappearwheneach
transactionisviewedinisolation.9
Recentasset-pricingevidenceisconsistentwiththisgreaterexposuretocommon
risk. Figure 3 shows that the market beta of publicly traded data center REITs
has risen from roughly 0.5 to around 1, indicating that their returns now move
much more closely with the broader equity market. Their exposure to the non-
AI component of the S&P 500 has also increased and is now comparable to
their exposure to AI stocks. Data centers therefore appear less like defensive
infrastructureassetsorahedgeagainstAI-relatedriskandmorelikepartofthe
samesystematicriskcomplex.
These developments do not imply that financial distress is imminent. Strong
growthinAIapplications,highutilization,andcontinuedimprovementsinmodel
capabilitycouldsupporttheprojectedinfrastructureandgeneratestablecashflows.
Butthecombinationofuncertaindemand,rapidtechnologicalchange,execution
bottlenecks,andhighleveragecreatesmeaningfuldownsideriskifexpectationsare
revised.Historicalinfrastructurebooms—fromrailroadstotelecommunications—
show that large, capital-intensive expansions become financially consequential
when demand falls short, financing conditions tighten, or there is a mismatch
between the adoption of a new technology and the maturity of the debt issued
to finance it. The relevant question is therefore not whether AI infrastructure is
alreadysystemicallyrisky,butunderwhatconditionsproject-levellossescould
becomecorrelatedandpropagateacrossfirmsandfinancialinstitutions.
VI. PolicyandResearchQuestions
The preceding analysis raises a set of policy and research questions that extend
beyondthedatacentersectoritself.ThecentralchallengeisthatAIinfrastructure
combineslarge-scalephysicalinvestmentwithcontractualandfinancialarrange-
9The$500billioncreditfacilitystoodupbyApollo,BlackRock,Blackstone,Brookfield,Goldman
Sachs,andKKRinAugust2026tofinanceNVIDIAchipsisagoodexample.NVIDIAwillprovide
a25%residualvalueguarantee,exposingittoasmuchas$125billionofbackstops.Itillustrates
thecircularitycreatedwhenadominantequipmentsupplierhelpsfinancecustomers’purchasesof
infrastructurebuiltarounditsownproducts.GoogleandBroadcomenteredintoasimilararrangement
tohelpfinanceacquisitionofitsTPUchips.

BrookingsPapersonEconomicActivity 14
   
   
   
   
   
                             
 ' D W H
 D W H %
 % H W D  Z L W K  W K H  6 	 3    
 % H W D  Z L W K  6 	 3      H [ F O   $ ,  V W R F N V
Figure3.RollingBetasofDataCenterREITReturnswiththeStockMarket
Notes:Theblacklineplotsthe36-monthrolling-windowbetaofdatacenterREITreturnswith
theS&P500value-weightedexcessreturn.Thebluelineplotsthe36-monthrolling-windowbeta
ofdatacenterreturnswiththecomponentoftheS&P500thatexcludesallAI-relatedstocks.The
dependentvariableisthevalue-weightedreturnondatacenterREITS,fromtheFTSENareitU.S.
RealEstateIndexSeries,minustheTreasurybillrate.Theindependentvariablesarethereturnon
theS&P500minustheT-billrate,the10-yearU.S.TreasurytotalreturnminustheT-billrate,and
thesize,value,profitability,andinvestmentfactorsoftheFama-Frenchfive-factormodelfrom
KennethFrenchdatalibrary.Inthesecondspecification,underlyingtheblueline,wereplacethe
excessreturnontheS&PwiththeexcessreturnontheS&P500excludingAIstocksandtheexcess
returnontheAIstocksintheS&P500.AIstocksaredefinedastheconstituentsoftheGlobalX’s
AIQETFonMarch18,2026.ThesampleismonthlyfromJanuary2018untilMarch2026.
mentsthatarestillevolvingandareonlypartiallyvisibleinconventionalcorporate
accounts.Themostimmediateprioritiesarethereforetoimprovemeasurement,
clarify disclosure, understand asset valuation and capital-structure choices, and
identify the conditions under which these exposures could become financially
consequential.
A first challenge is measurement. The physical capital supporting AI is dis-
tributed across data center buildings, power systems, networking infrastructure,
andspecializedchips,whiletheassociatedfinancialexposureisdistributedacross
corporate balance sheets, leases, joint ventures, guarantees, project debt, and
special-purposevehicles.Reportedhyperscalercapitalexpendituresthereforecap-
tureonlypartofthebuildout.Acentraltaskforresearchersandpolicymakersisto
construct measures that identify not only who legally owns each asset, but also
whobearstheunderlyingdemand,refinancing,andresidual-valuerisk.Ongoing
work by Van Nieuwerburgh and Su (2026) as well as by private data providers
suchasAtriumdata.aitriangulatesmultipledatasourcestobegintoaddressthis
measurementgap.
Asecondsetofquestionsconcernsdisclosureandaccounting.Conventional
measuresofcorporateleveragemaybeincompletewheneconomicallyimportant
obligationsmigratetoseparatelyfinancedvehiclesorarisethroughfutureleases
andcontingentguarantees.Moreinformativedisclosurewouldmapproject-level
debt,equityinterestsinjointventures,futureleasecommitments,residual-value
guarantees,constructionguarantees,tenantconcentration,renewaloptions,andthe

15 VANNIEUWERBURGH
assumedrecoveryvaluesofspecializedassets.Theobjectiveneednotbetoeliminate
off-balance-sheetfinancing,whichcanservelegitimateeconomicpurposes,butto
maketheresultingcommitmentsandrisktransfersmoretransparent.
Athirdissueisvaluationandcapital-structuredesign.AIinfrastructurecombines
long-livedbuildingsandpowersystemswithhardwarewhoseeconomiclifemay
bemuchshorterandmoreuncertain.Thisraisesbasicquestionsaboutdepreciation,
collateral values, lease duration, refinancing risk, and the appropriate maturity
ofdebt.Italsocreatesincentivestoseparateinfrastructure-intensiveassetsfrom
high-growthoperatingcompaniesinordertopreservereportedcapitalintensityand
valuationmultiples.Researchisneededtodeterminewhethercurrentaccounting
and performance measures adequately capture the economic cost of the capital
employed.
Afourthsetofquestionsconcernsfinancialstability.Itwouldbeprematureto
concludethatAIinfrastructurealreadyposessystemicriskcomparabletoearlier
credit booms. The more relevant questions are how much exposure is held by
banks,insurers,privatecreditfunds,securitizationvehicles,andotherinstitutional
investors;howconcentratedthoseclaimsareinthesametenantsandhowsensitive
toAIdemandforecasts;andhowlosseswouldpropagateunderajointdeclinein
utilization,collateralvalues,andrefinancingcapacity.Off-balance-sheetstructures
matter in this context not because they necessarily increase aggregate risk, but
becausetheymaymakecorrelatedexposureshardertoobservebeforeadownturn.
Morebroadly,theAIbuildoutoffersanunusualopportunitytostudyhowmodern
economies finance a general-purpose technology in real time. The institutions,
contracts, accounting practices, and investor base supporting this infrastructure
arestillbeingformed.Thiscreatesavaluableresearchsettingforunderstanding
howfinancingcapacityexpands,howownershipandriskbecomeseparated,and
when financial innovation improves risk sharing rather than obscuring leverage
andtailriskexposure.Themostimportantpolicycontributionatthisstagemay
thereforebetoimprovemeasurementandtransparencywhilethecapitalstructure
oftheindustryisstillevolving.
ConflictofInterestDisclosure:Theauthorhasnoconflictsofinteresttodisclose.

BrookingsPapersonEconomicActivity 16
References
Acemoglu,D.(2025).ThesimplemacroeconomicsofAI.EconomicPolicy40(121),
13–58.
Arun, A. (2025, November). Bubble or nothing: Data center project finance.
Workingpaper,CenterforPublicEnterprise.
Baily,M.N.,D.M.Byrne,A.Kane,andP.Soto(2025). GenerativeAIatthecross-
roads:Lightbulb,dynamo,ormicroscope? arXivpreprintarXiv:2505.14588.
Brandsaas, E. E., D. Garcia, R. Kurtzman, J. Nichols, and A. Zytek (2025,
December). Estimatingaggregatedatacenterinvestmentwithproject-leveldata.
TechnicalReport2025-109,BoardofGovernorsoftheFederalReserveSystem.
CBRE(2026). Globaldatacentertrends2026. Technicalreport,CBRE. Accessed
July2026.
Chung,H.K.andL.Veldkamp(2024). Dataandtheaggregateeconomy. Journal
ofEconomicLiterature.
Couper,E.A.,J.P.Hejkal,andA.L.Wolman(2003). Boomandbustintelecom-
munications. Federal Reserve Bank of Richmond Economic Quarterly 89(4),
1–24.
Coval,J.,J.Jurek,andE.Stafford(2009). Theeconomicsofstructuredfinance.
JournalofEconomicPerspectives23(1),3–25.
Cranmer,H.J.(1960). Canalinvestment,1815–1860. InW.N.Parker(Ed.),Trends
intheAmericanEconomyintheNineteenthCentury,Volume24ofStudiesin
IncomeandWealth,pp.547–570.Princeton,NJ:PrincetonUniversityPress.
Crouzet,N.,J.C.Eberly,A.L.Eisfeldt,andD.Papanikolaou(2022).Theeconomics
ofintangiblecapital. JournalofEconomicPerspectives36(3),29–52.
DeMarzo, P. M. (2005). The pooling and tranching of securities: A model of
informedintermediation. JournalofFinance60(1),1–35.
Eisfeldt, A. L., G. Schubert, and M. B. Zhang (2023). Generative ai and firm
values. WorkingPaper31222,NationalBureauofEconomicResearch.
Farboodi,M.andL.Veldkamp(2026). Amodelofthedataeconomy. Reviewof
EconomicStudies.
Federal Highway Administration (2014). Total disbursements for highways, by
function,1945–2014. HighwayStatistics2014,TableDISB-C. AccessedJuly
2026.
Fernald, J. G. (1999). Roads to prosperity? assessing the link between public
capitalandproductivity. AmericanEconomicReview89(3),619–638.
Gallman,R.E.(1966). Grossnationalproductintheunitedstates,1834–1909. In
D.S.Brady(Ed.),Output,Employment,andProductivityintheUnitedStates
after1800,pp.3–76.NewYork:NationalBureauofEconomicResearch.

| 17  |     |     |     | VANNIEUWERBURGH |     |
| --- | --- | --- | --- | --------------- | --- |
Gargano,A.andM.Giacoletti(2025). Subsidizingthecloud:U.s.stateincentives
| todatacenters. | Workingpaper/SSRN5881105. |     |     |     |     |
| -------------- | ------------------------- | --- | --- | --- | --- |
Gete,P.andA.Mercader(2026). Datacentermortgagesandoriginate-to-distribute.
Workingpaper.
GreenStreet(2026,January). Datacenteroutlook. Sectoroutlookreport.
Haskel, J. and S. Westlake (2017). Capitalism without Capital: The Rise of the
| IntangibleEconomy. | PrincetonUniversityPress. |     |     |     |     |
| ------------------ | ------------------------- | --- | --- | --- | --- |
JLL (2026, January). 2026 global data center outlook. Technical report, Jones
| LangLaSalle. | AccessedJuly2026. |     |     |     |     |
| ------------ | ----------------- | --- | --- | --- | --- |
Johnston, L. D. and S. H. Williamson (2026). What was the u.s. gdp then?
| MeasuringWorth. | AccessedJuly2026. |     |     |     |     |
| --------------- | ----------------- | --- | --- | --- | --- |
Jones,C.I.andC.Tonetti(2020). Nonrivalryandtheeconomicsofdata. American
EconomicReview110(9),2819–2858.
Jovanovic,B.andP.L.Rousseau(2005). Generalpurposetechnologies. Handbook
ofEconomicGrowth1,1181–1224.
McKinsey&Company(2025,April). Thecostofcompute:A$7trillionraceto
| scaledatacenters. | PublishedApril28,2025. |     |     |     |     |
| ----------------- | ---------------------- | --- | --- | --- | --- |
Moody’sRatings(2025,December). Corporateabs–u.s.:2026outlook—aiand
usedassetdemandtoaidabsqualityandcollateralvalues. Ratingsoutlook.
Moody’sRatings(2026a,February). Accounting–u.s.:Hyperscalers’reported
ai-related lease commitments may understate economic risk. Accounting
commentary.
Moody’sRatings(2026b,January).Datacenters–global:2026outlook—capacity
growthremainsrobustastenantsprioritizespeedtomarket. Ratingsoutlook.
Moody’sRatings(2026c,September).USdatacentersseektoavoidgridconnection
| delayswithon-site‘behind-the-meter’power. |                                                  |         | Moody’sInsights. |         |       |
| ----------------------------------------- | ------------------------------------------------ | ------- | ---------------- | ------- | ----- |
| Morgan Stanley                            | Research                                         | (2025). | Ai is now        | a macro | vari- |
| able.                                     | https://www.morganstanley.com/insights/articles/ |         |                  |         |       |
| ai-market-trends-institute-2026.          |                                                  |         | Accessed2026.    |         |       |
NVIDIA(2026,May). Nvidianvl72aifactory:Enterprisereferencearchitecture.
Technicalreport,NVIDIA. LastupdatedMay18,2026;accessedJuly2026.
Rhode,P.W.(2002).Gallman’sannualoutputseriesfortheunitedstates,1834–1909.
WorkingPaper8860,NationalBureauofEconomicResearch.
Rungcharoenkitkul,P.(2026,July). Theaiinvestmentrace. BISWorkingPaper
1367,BankforInternationalSettlements.
Soto, P. E., M. Thieu, and J. S. Allen (2026, July). The AI buildout and the
economy:PubliclyavailabledatatoassessAI’simpact. FEDSNotes,Boardof
| GovernorsoftheFederalReserveSystem. |     |     | July17,2026. |     |     |
| ----------------------------------- | --- | --- | ------------ | --- | --- |

BrookingsPapersonEconomicActivity 18
Turner & Townsend (2025, November). Data centre construction cost index
2025–2026. Technicalreport,Turner&Townsend. AccessedJuly2026.
Ulmer, M. J. (1960). Capital in Transportation, Communications, and Public
Utilities: Its Formation and Financing. Princeton, NJ: Princeton University
Press.
VanNieuwerburgh,S.andZ.Su(2026,November). Cloudsofcredit:Mappingthe
financialwebbehindaicompute. Workingpaper,ColumbiaBusinessSchool.
A. RepresentativeAICampusCost
WeestimatetheinitialcapitalcostofarepresentativeAItrainingcampuswith200
MWoftotalfacilitypower.Assumingapowerusageeffectiveness(PUE)ratioof
1.2, the facility supports approximately 166.7 MW of critical IT capacity. This
PUEratioisconsistentwithCleanviewdataonfacilitiesthatreportbothmeasures.
Theremainingapproximately33.3MWpowerscooling,electricalconversionand
distribution,lighting,andothernon-ITfacilityoperations.
Weassumethatthedatacenterfacilitycosts$11millionperMWoftotalpower
capacity,implyingaconstructioncostof$2.2billion.Thisbenchmarkiscloseto
the$11.3million-per-MWglobalconstructioncostforecastbyJLL(2026).My
estimateishigherthanthe$8.9millionaverageofCleanview’sestimatedrealestate
investmentperMWofcapacityfordatacentersthatbecameoperationalin2025
and2026.ThisisconsistentwithevidencefromTurner&Townsend(2025)that
liquid-cooledU.S.datacenterscost7–10percentmorethanotherwisecomparable
air-cooled facilities, and with CBRE (2026), who emphasize continuing cost
pressure from high-density cooling requirements, power-equipment constraints,
andspecializedlabor.
Weseparatelyallow$0.4billionforenergyinfrastructureinvestment,equivalent
to$2millionperMWoftotalfacilitycapacity.Thisinvestmentcapturesboththe
costofnewpowergeneration,eitherbyutilitiesprovidingpowerviathegridor
bythedeveloperbuildingitsownbehind-the-meterpowergenerationcapacity,as
wellasthesubstations,transmissionupgrades,andgridinterconnection.Moody’s
Ratings(2026c)estimatesthatmeetingthesurgeinU.S.datacenterpowerdemand
requires45GWofnewpowergenerationcapacityby2030,carryinganestimated
$110billioncost.Thisamountsto$2.44millionperMW,andthatiswithoutthe
directcosttothedatacentersofconnectingtothegrid,andwithoutpotentialcosts
ofimprovingthepowertransmissioninfrastructure.Thus,my$2millionperMW
estimateforthepowercomponentislikelyconservative.
WeestimateITcostsusingNVIDIA’sGB300NVL72rack-scalesystem.NVIDIA
reportspowerrequirementsofapproximately142kWperrack(NVIDIA,2026),
implying that the campus can accommodate approximately 1,170 high-density

19 VANNIEUWERBURGH
racks.10 Weassumeacostof$4.0millionperintegratedGB300NVL72system,
or $4.68 billion in total. This price already includes the GPUs, attached high-
bandwidth memory, Grace CPUs, NVLink switching, power systems, and the
physicalrack.Weadd10percentoftherackcostfortheexternalnetworkfabric
andfiber,5percentforsharedstorage,and5percentforcluster-levelinstallation,
integration,andcommissioning.TheresultinginstalledITcostisapproximately
$4.8millionperrack,or$5.62billionintotal,equivalenttoabout$34millionper
MWofcriticalITcapacity.Ontheonehand,sincethiscostisforastate-of-the-art
ITarchitecture,itmaybesomewhathigherthantheaverageinstalledarchitecture.
Ontheotherhand,thecostofquality-adjusteddatacenterITappearstoberising.
Table2.IllustrativeCostofa200MWAITrainingCampus
Component Assumption Cost Share
($billions) (%)
Datacenterfacility 200MW×$11m 2.200 26.8
Incrementalpowerinfrastructure Campus-levelallowance 0.400 4.9
ITequipment 1,170racks×$4.8m 5.616 68.4
IntegratedGB300NVL72systems 1,170racks×$4.0m 4.680 57.0
Externalnetworkfabricandfiber 10%ofrack-systemcost 0.468 5.7
Shareddatastorage 5%ofrack-systemcost 0.234 2.8
Integrationandcommissioning 5%ofrack-systemcost 0.234 2.8
Totalcost200MWdatacenter 8.216 100.0
Notes:Thecampushas200MWoftotalfacilitypower,equivalentto166.7MWofcriticalITcapacityata
PUEof1.2.Therackcountisinterpretedasacluster-equivalentmeasure:the142kWperrackdenominator
allocatesthecriticalITloadacrossfullyconfiguredcomputecapacity,includingeachrack’sproratashareof
externalnetworkingandstoragepower.Thenetwork,storage,andintegrationrowsarecostallowancesrather
thanadditionalpowerloads.IndentedrowssumtototalITequipment.AppendixAprovidesdetails.
The resulting initial capital cost is approximately $8.2 billion or $41 million
perMW.Thedatacenterfacilityandincrementalpowerinfrastructureaccountfor
about32percentofthetotal,whiletheinstalledITsystemaccountsforabout68
percent.
For the aggregate investment calculations, we use a benchmark cost of $41
millionperMWoftotalfacilitypowerin2025,withcostperMWincreasingby
4 percent per year. Thus, capacity completed in year 𝑡 is valued at $41 million
×1.04 𝑡−2025 perMW,includingthefacility,incrementalpowerinfrastructure,and
10Weinterpretthisrackcountasacluster-equivalentcapacitymeasure.Thatis,eachGB300
NVL72rackrepresentsnotonlytherack-scalecomputesystemitself,butalsoitsproratashareofthe
externalnetwork,storage,andintegrationlayerrequiredtooperatethecluster.Underthisconvention,
the166.7MWcriticalITloadisallocatedacrossfullyconfiguredAI-computecapacity,ratherthan
onlytheGPUracknameplatedraw.Thenetwork,storage,andintegrationallowancesbeloware
thereforecostmarkupsappliedtothesamecluster-equivalentunitofcapacity,notadditionalpower
loadslayeredontopofthe166.7MWITbudget.

BrookingsPapersonEconomicActivity 20
installed IT system. The same formula deflates the cost of capacity completed
before 2025. Each completion cohort is valued at its completion-year cost per
MW,whichappliestoallexpendituresassociatedwiththatcohort,includingthose
incurredbeforecompletion.
B. DataCentersCapacityCount
DataCenterProjects. WemeasureU.S.datacentercapacityusingproject-level
records from Cleanview, accessed on September 12, 2026 data. The database
contains3,423projectsandreportsaprojectidentifier,projectname,developer,
totalfacilitycapacity(MW),criticalITcapacity(MW),completionyear,county,
state,landarea,buildingarea,estimatedinvestment,capitalexpenditure,latitude,
longitude,andlinkstotheunderlyingsources.Cleanviewclassifieseachproject
as operational, under construction, planned, or canceled. We exclude the 46
canceled projects, leaving 3,377 active projects: 1,287 operational, 462 under
construction,and1,628planned.Completionyeardenotesthereportedoperating
yearforoperationalprojectsandtheexpectedcompletionyearforprojectsunder
constructionorplanned.Projectsunderconstructionreceivethesamerealization
treatmentasplannedprojectsbelow.
Imputing Missing Capacity. Capacity is reported for 3,010 of the 3,377 ac-
tive projects and is missing for 367. We impute the missing values using a
model estimated on all active projects with positive reported capacity. The de-
pendent variable is the natural logarithm of capacity in MW. The covariates
arelog(1+landacres/100),log(1+buildingsquarefeet/100,000),andlog(1+
capitalexpenditure/$1billion),togetherwithaseparatemissing-valueindicator
for each covariate. Capital expenditures are non-missing for 100 out of the 367
projectswithmissingcapacity.Themodelincludescompletion-yearfixedeffects,
with 2024 as the omitted category. Operational and planned projects without a
reported completion year receive separate missing-year effects; projects under
construction are grouped with planned projects. We also include regularized
county-by-stateanddevelopereffects.Developernamesarenormalizedtocombine
commonaliases,suchasAmazonandAWS,GoogleandAlphabet,andMetaand
Facebook. A developer receives a separate effect only if the estimation sample
containsatleast20ofitsprojectswithreportedcapacity;allremainingdevelopers
formtheomittedOthercategory.Thisruleproduces18named-developergroups.
Countyanddevelopereffectsareshrunktowardzerousingaridgepenaltyselected
by five-fold cross-validation; the selected penalty is 𝜆 = 1. The regression has
3,010observationsandan 𝑅2 of0.830inlogs.
Exponentiatingafittedlogvalueestimatesaconditionalgeometricmeanrather
thanexpectedcapacityinlevels.WethereforeapplyDuan’ssmearingcorrection,
whichyieldsanestimatedsmearingfactorof1.1313.Tolimitextrapolation,imputed

| 21  |     |     |     |     | VANNIEUWERBURGH |     |
| --- | --- | --- | --- | --- | --------------- | --- |
valuesarecappedat2,000MW.Thiscapaffects13predictions.Weimputecapacity
for43operationalprojects,10projectsunderconstruction,and314plannedprojects,
adding118.2GWintotal.
CapacityEstimates. Table3reportsprojectcountsandcapacitybycompletion
year before applying any realization adjustments. The database identifies 1,009
operationalprojectscompletedbytheendof2024oroperatingwithoutareported
completion year. Together, these projects represent 40.5 GW, of which 1.3 GW
is imputed. The 2025 category contains 187 projects and 13.8 GW. Seven of
these projects, representing 0.6 GW, remain classified as under construction or
planneddespiteareported2025completionyear;wetreatthemasoperationalin
therealizationscenariobelow.The2026categorycontains98operationalprojects
representing9.4GW,145projectsunderconstructionrepresenting12.9GW,and
50plannedprojectsrepresenting6.3GW.Intotal,557.1GWofdatacentercapacity
is represented in the database, including imputed capacity, compared with the
installedbaseof40.5GWattheendof2024.
Table3.Operational,UnderConstruction,andPlannedU.S.DataCenterCapacityby
CompletionYear
|                | Observedcapacity |       | Imputedcapacity |       | Total    |       |
| -------------- | ---------------- | ----- | --------------- | ----- | -------- | ----- |
| Completionyear | Projects         | GW    | Projects        | GW    | Projects | GW    |
| Before2025     | 971              | 39.1  | 38              | 1.3   | 1,009    | 40.5  |
| 2025           | 184              | 13.6  | 3               | 0.1   | 187      | 13.8  |
| 2026           | 281              | 26.9  | 12              | 1.7   | 293      | 28.7  |
| 2027           | 381              | 41.0  | 24              | 4.7   | 405      | 45.7  |
| 2028           | 346              | 42.4  | 23              | 5.4   | 369      | 47.9  |
| 2029           | 145              | 16.7  | 8               | 1.5   | 153      | 18.2  |
| 2030           | 103              | 12.5  | 6               | 1.8   | 109      | 14.3  |
| 2031           | 55               | 11.7  | 5               | 2.5   | 60       | 14.2  |
| 2032           | 41               | 7.1   | 5               | 2.5   | 46       | 9.5   |
| After2032      | 20               | 2.2   | 9               | 8.3   | 29       | 10.5  |
| Planned,nodate | 483              | 225.6 | 234             | 88.4  | 717      | 313.9 |
| Total          | 3,010            | 438.9 | 367             | 118.2 | 3,377    | 557.1 |
Notes:Thetableincludesoperational,under-construction,andplannedprojectsand
excludescanceledprojects.“Observed”denotescapacityreportedbyCleanview;“im-
puted”denotescapacityestimatedusingthemodeldescribedinthetext.“Before2025”
includesoperationalprojectswithoutareportedyear,and“After2032”includesprojects
dated2033orlater.Norealizationadjustmentsareapplied.
CapacityOperationalby2032. WenextestimatetheadditionalU.S.datacenter
capacitythatbecomesoperationalbetween2025and2032.Thisquantitydiffers
fromtheannouncedpipelinebecauseplannedprojectsmaybereducedinscale,
abandoned,delayedbeyond2032,orcompletedasannounced.

| BrookingsPapersonEconomicActivity |     |     |     |     |     | 22  |
| --------------------------------- | --- | --- | --- | --- | --- | --- |
Realizationratesbelowonereflectseveralconstraintsonprojectcompletion.
Securing transmission capacity, grid interconnection, transformers, and firm
generationcantakesubstantiallylongerthanacquiringland.Equipmentavailability
andskilledlaboralsolimitthepaceofconstruction.Someprojectsdependonlong-
termcommitmentsfromhyperscalersorfrontierAIlaboratories,whilefinancing
costs may rise when projects are funded outside hyperscalers’ balance sheets.
Finally, local moratoria and utility-commission scrutiny can delay projects or
reducetheirscale.
Wethereforeinterpretthecalculationasascenarioforrealizedcapacity,notas
aforecastthateveryprojectisbuiltonitsreportedschedule.Projectswithouta
reportedcompletiondatearetreatedasrelativelyearly-stagedevelopments:some
arecompletedby2032,someafter2032,andsomeneverreachcompletion.
Specifically,capacityassociatedwithoperationalprojectsisincludedwithout
adjustment, as is all capacity with a reported 2025 completion year. For each
remaining planned or under-construction category, we assign separate shares
to completion by 2032, completion after 2032, and non-realization. For dated
projects through 2032, the share completed by 2032 declines with the reported
completionhorizonandislowerwhencapacitymustbeimputed,reflectingthe
greateruncertaintysurroundingprojectsforwhichnocapacityhasbeendisclosed.
Theresidual“Never”categorycapturescancellationanddownsizing;therealization
sharesshouldthereforebeinterpretedascapacity-weightedoutcomesratherthan
project-levelcancellationprobabilities.
Table4.PlannedandUnder-ConstructionProjectRealizationAssumptionsandU.S.Data
CenterCapacityOutcomes
|     | Observedcapacity |     | Imputedcapacity |     | Capacityoutcome(GW) |     |
| --- | ---------------- | --- | --------------- | --- | ------------------- | --- |
Completion By2032 After2032 By2032 After2032 By2032 After2032 Never
| 2025           | –   | –   | –   | –   | 13.8  | 0.0 0.0     |
| -------------- | --- | --- | --- | --- | ----- | ----------- |
| 2026           | 90% | 0%  | 80% | 0%  | 26.6  | 0.0 2.1     |
| 2027           | 80% | 5%  | 65% | 10% | 35.8  | 2.5 7.3     |
| 2028           | 70% | 10% | 55% | 15% | 32.7  | 5.1 10.1    |
| 2029           | 60% | 15% | 45% | 20% | 10.7  | 2.8 4.7     |
| 2030           | 50% | 20% | 35% | 25% | 6.9   | 3.0 4.5     |
| 2031           | 40% | 25% | 25% | 30% | 5.3   | 3.7 5.2     |
| 2032           | 30% | 30% | 20% | 30% | 2.6   | 2.9 4.1     |
| After2032      | 0%  | 50% | 0%  | 50% | 0.0   | 5.2 5.2     |
| Planned,nodate | 20% | 30% | 10% | 25% | 54.0  | 89.8 170.2  |
| Total          |     |     |     |     | 188.3 | 114.9 213.5 |
Notes:Ratesapplyonlytoplannedandunder-constructionprojects;operationalcapacityandall2025
capacityareincludedinfull.“Never”istheresidualcapacitynotcompleted.Columnsmaynotsumexactly
becauseofrounding.
Table 4 divides the 516.7 GW gross post-2024 pipeline into three outcomes.
Our central scenario has 188.3 GW becoming operational by the end of 2032,

23 VANNIEUWERBURGH
114.9GWcompletedafter2032,and213.5GWnevercompleted.The188.3GW
buildoutconsistsof22.5GWassociatedwithprojectsthatareoperationalin2025
or2026,147.2GWofplannedorunder-constructioncapacityforwhichMWare
observed,and18.6GWforwhichMWareimputed.Projectscompletedbytheend
of2024,togetherwithoperationalprojectswithoutareportedcompletionyear,are
partofthepre-2025installedbaseandareexcludedfromthebuildoutcalculations.
Plannedprojectswithoutareportedcompletiondatereceiveseparatetreatment
becausethedatabaseprovidesnodirectbasisforassigningthemtoaparticularyear.
Forreportedcapacity,weassumethat20percentiscompletedby2032,30percent
iscompletedafter2032,and50percentisneverrealized.Forimputedcapacity,the
correspondingsharesare10percent,25percent,and65percent.Consequently,of
the313.9GWassociatedwith717plannedorunder-constructionprojectswithout
acompletiondate,54.0GWiscompletedby2032,89.8GWiscompletedafter
2032, and 170.2 GW is never completed. Capacity is imputed for 234 of these
projects.Becausethiscategoryaccountsformostofthegrosspipeline,itsultimate
realizationremainsthelargestsourceofuncertaintyinthecentralscenario.
Interpreting the category-specific “Never” shares as probabilities of whole-
projectcancellation,ourassumptionsimplythat32.6percentofthe2,090planned
andunder-constructionprojects,orapproximately680projects,areneverbuilt.The
correspondingcapacity-weightednon-realizationshareis43.2percent,representing
213.5GWofthe494.1GWassociatedwiththeseprojects.Ourimpliedproject-
countcancellationrateisveryclosetothe33percentabandonmentratereported
byBrandsaasetal.(2025)usingDodgeConstructionNetworkdata,andtotheir30
percentrateforprojectsvaluedabove$250million.Capacity-basednon-realization
alsoencompassesdownsizing.
AnnualDataCenterInvestment,2025–32. Wetranslatethecapacityscenario
into annual investment in data centers, power infrastructure, and IT equipment.
We assume a total cost of $41 million per MW for capacity completed in 2025,
increasingby4percentannuallyforsubsequentcompletioncohorts.
Because it takes time to build complex datacenter campuses, some project
expendituresprecedecompletion.Weallocate5.122percenttoeachofyears𝑡 −3
and𝑡−2,17.561percenttoyear𝑡−1,and72.195percentto𝑡,theyearinwhichthe
datacenterbecomesoperational.Annualinvestmentthereforeincludesspending
onprojectscompletedinthatyearandinthefollowingthreeyears.
Thisspecificcostallocationismotivatedbythefollowingobservations.Much
of the power infrastructure needs to be built first. We allocate it to years 𝑡 −3
and 𝑡 −2. Early expenses on real estate include land acquisition and soft costs
associatedwithengineering,architects,andobtainingpermits.Landandsoftcosts
eachapproximatelyaccountfor10%ofthedevelopmentbudget.Weallocatethose
toyears𝑡−3and𝑡−2.Theremaining80%issplitintohardcostsofdevelopment
of the building (40%) and costs to equip the building with cooling and backup
powergenerators(40%).Weallocatethosetwocategoriesofexpensesequallyto

BrookingsPapersonEconomicActivity 24
years 𝑡 −1 and 𝑡. On the IT side, we assume that 10% of the costs are incurred
inyear𝑡 −1and90%inyear𝑡.EventhoughGPUsareoftenorderedinadvance
throughpurchasecommitments,wearenotawareofrequirementstopayforthem
in advance. Applying these assumptions to our $2 million per MW estimate of
powercosts,$11millionperMWofrealestate,and$28millionperMWofIT,we
arriveatcostssharesof5.122%inyears𝑡−3and𝑡−2,17.561%inyear𝑡−1and
72.195%inyear𝑡.
Let𝐾 𝑡 denoteGWofcapacitycompletedinyear𝑡,andlet𝑐 𝑡 = $41million×
1.04 𝑡−2025 denotethecostperMWforthecompletioncohort𝑡.Allexpenditures
onacohortarevaluedatitscompletion-yearcost.Annualinvestmentis
𝐼 𝑠 = 0.72195𝑐 𝑠 𝐾 𝑠 +0.17561𝑐 𝑠+1 𝐾 𝑠+1 +0.05122𝑐 𝑠+2 𝐾 𝑠+2 +0.05122𝑐 𝑠+3 𝐾 𝑠+3 .
(1)
Forthepurposeofcalculatingtheannualinvestment,wedistributethe54.0GW
of no-date capacity completed by 2032 evenly over the five years from 2028 to
2032.The89.8GWofno-datecapacitycompletedafter2032andthe19.9GWof
datedcapacitydelayedbeyond2032aredistributedevenlyoverthefiveyearsfrom
2033to2037.The5.2GWofprojectswithareportedcompletionyearafter2032
remaininthatreportedyear.Theseprojectscontributetoinvestmentthrough2032
onlytotheextentthattheirpre-completionexpendituresfallwithinthe2025–2032
measurementwindow.Capacitythatisnevercompletedgeneratesnoinvestment.
Operationalcapacitywithoutareportedcompletionyearisincludedininstalled
capacitybutexcludedfromtheinvestmentschedule.
Table5reportsannualinvestmentanditsratiotonominalGDP.NominalGDP
is$30.762trillionin2025andisassumedtogrowby4percentannually,thesame
rate ascompletion-cohort cost perMW. Thescenarioimplies $8.973trillionof
investment during 2025–32, equivalent to 3.17 percent of cumulative nominal
GDP.Thearithmeticaverageoftheeightannualinvestment-to-GDPratiosis3.22
percent.
If nominal GDP were to grow at 6% per year (rather than the baseline 4%
peryear)overthe2025–32period,maybeduetoAI-drivenproductivitygrowth,
investmentwouldconstitute2.95%ofcumulativeGDP.IfGDPweretogrowat
8%peryear,theinvestmentsharewouldbe2.74%ofcumulativeGDP.
Our estimates cover only the initial construction and equipping of projects
reported as of September 12, 2026, excluding subsequent pipeline growth and
IT replacement investment. For example, capacity commissioned in 2025–26
mayrequiresubstantialGPUandrelatedequipmentreplacementbyaround2030,
whilebuildingsandpowerinfrastructureremainusable.Theseexclusionsmake
the investment estimate conservative; the calculation also does not incorporate
component-specificdepreciation.

25 VANNIEUWERBURGH
Table5.Scenario-ImpliedU.S.DataCenterInvestment,2025–32
| Year    | Investment  | NominalGDP  | Investment/GDP |           |
| ------- | ----------- | ----------- | -------------- | --------- |
|         | ($billions) | ($billions) |                | (percent) |
| 2025    | 790         | 30,762      |                | 2.6       |
| 2026    | 1,253       | 31,992      |                | 3.9       |
| 2027    | 1,597       | 33,272      |                | 4.8       |
| 2028    | 1,717       | 34,603      |                | 5.0       |
| 2029    | 978         | 35,987      |                | 2.7       |
| 2030    | 886         | 37,427      |                | 2.4       |
| 2031    | 863         | 38,924      |                | 2.2       |
| 2032    | 889         | 40,481      |                | 2.2       |
| 2025–32 | 8,973       | 283,448     |                | 3.17      |
Notes:InvestmentusesthecapacityoutcomesinTable4,a2025costof$41
millionperMW,4percentannualcompletion-cohortcostandGDPgrowth,
andtheexpenditureprofileinequation(1).Thefinalratioiscumulative
investmentdividedbycumulativeGDP.Theinvestmentnumbersinclude
expendituresincurredduring2025–32ondatacenterscompletedafter2032.
C. HistoricalInvestmentBooms
ThisappendixdocumentstheconstructionofthehistoricalcomparisonsinTable1.
For each episode, we measure average annual capital expenditure as a share of
contemporaneousGDPovertheprincipalbuildoutperiod.Becausetheunderlying
historicalsourcesdifferinscopeandaccountingconventions,theestimatesshould
beinterpretedasapproximatemeasuresofthescaleofeachinvestmentboomrather
thanasperfectlyharmonizednational-accountingseries.
Canal investment is based on the annual construction-expenditure estimates
assembled by Cranmer (1960). During the principal canal boom of 1836–1841,
annualinvestmentrosefrom$4.4milliontoapeakof$14.3millionin1840before
decliningto$11.7millionin1841.Dividingtheseexpendituresbycontemporaneous
nominalGDPfromJohnstonandWilliamson(2026),canalinvestmentaveraged
approximately0.66percentofGDPover1836–1841andpeakedat0.90percentin
1840.
Railroad investment is based on Gallman’s revised annual series for railroad
constructionandhisannualnational-productestimates,bothmeasuredinconstant
1860 dollars and reported by Rhode (2002). Gallman (1966) constructed the
revisedinvestmentseriesusingimprovedestimatesofconstructioncostsandannual
information on railroad mileage built. Over 1870–1890, railroad construction
investmentaveraged2.24percentofGDP;theannualshareexceeded4percentin
1870and1881.Thismeasurecoversrailroadconstructionandthereforeexcludes
atleastsomeinvestmentinlocomotivesandrollingstock.
Electrificationinvestmentisbasedontheannualgrosscapitalexpenditureseries
for electric light and power assembled by Ulmer (1960). The measure includes
private and municipally owned generation, transmission, and distribution plant

BrookingsPapersonEconomicActivity 26
and equipment, but excludes land and complementary investment in electrical
machinerybyelectricityusers.Foryearsbefore1923,weallocateUlmer’smunicipal-
investmenttotalsacrossyearsinproportiontoprivateinvestment,consistentwith
hisconstructionoftheannualseries.Dividingcurrent-dollarinvestmentbyannual
nominalGDPfromJohnstonandWilliamson(2026),wefindthatelectric-utility
investmentaveraged0.50percentofGDPduring1905–1925andpeakedat0.96
percentin1924.
HighwayinvestmentisbasedontheFederalHighwayAdministration’sannual
seriesforcapitaloutlaysbyfederal,state,andlocalgovernments(FederalHighway
Administration, 2014). Capital outlays include land acquisition, engineering,
constructionandreconstruction,rehabilitation,andrelatedhighwayimprovements.
DividingtheseexpendituresbyannualnominalGDP,wefindthathighwaycapital
investmentaveraged1.13percentofGDPduring1956–1973andpeakedat1.32
percentin1958.
Telecommunications investment is measured as private fixed investment in
communicationsequipmentandcommunicationsstructuresintheBEAnational
accounts.Thiscapturesbothfiberandothernetworkstructuresandtheswitches,
routers, and related communications equipment purchased across the economy.
DividingtheseexpendituresbynominalGDP,wefindthatinvestmentaveraged
1.10 percent of GDP during the 1996–2003 telecom boom and peaked at 1.39
percentin2000.ThesedataareconsistentwithCouperetal.(2003),whodocument
thesharpriseandsubsequentcollapseincommunicationsinvestmentsurrounding
theexpansionoflong-haulfibernetworks.
The annual investment-to-GDP ratio for the AI buildout, described in Ap-
pendixB,averages3.22percentover2025–2032andpeaksat4.96percentin2028.
Totalinvestmentoverthisperiodis$8.973trillion,equivalentto3.17percentof
cumulativenominalGDP.
Historicalcomparisonsbasedongrossinvestmentrequirecautionbecausethe
assetscreatedhavedifferenteconomiclives.Canals,railroads,andfiberopticcables
often provided services for decades, whereas GPUs may become economically
obsolete within three to six years. The AI buildout therefore generates less net
capitalformationperdollarofgrossinvestmentthanmanyearlierinfrastructure
booms, although buildings, power connections, and other components of data
centersremainlong-lived.
D. RevenueRequiredtoSupporttheInvestment
This appendix considers the revenues required for the data center investment
describedinAppendixBtoearnagivenunleveredreturn.Theexerciseisnota
forecastofAIrevenues.Rather,itcalculatesthematureannualrevenuerequiredto
recovertheinvestment,replacedepreciatingcapital,andcompensateinvestorsfor
theopportunitycostofcapital.

27 VANNIEUWERBURGH
We use the capacity outcomes reported in Table 4. We exclude capacity that
becameoperationalbefore2025.Projectswithreportedcompletionyearsretain
those years. Table 4 assumes that 54.0 GW of planned and under-construction
projectswithoutareportedcompletiondatearecompletedby2032.Weallocate
thiscapacityequallyacross2028–2032.Weincludeonlycapacitycompletedin
2025–32intherevenuecalculation.
Foreachcompletioncohort,𝑄 𝑡 measuresthetotalcostofthecapacitycompleted
inyear𝑡:
𝑄 𝑡 = 𝑐 𝑡 ×𝐾 𝑡 . (2)
Becauseexpendituresoccurbeforecapacitybeginsgeneratingrevenue,investors
mustalsobecompensatedforcapitalcommittedduringconstruction.Underthe
expenditure profile in equation (1), one dollar of project cost has a value at
commissioning,usinganannualcostofcapitalof𝑟,of
𝜙 = 0.05122(1+𝑟)3+0.05122(1+𝑟)2+0.17561(1+𝑟)+0.72195. (3)
Thecapitalbaseatthedatecohort𝑡 becomesoperationalistherefore
𝐵 𝑡 = 𝜙𝑄 𝑡 . (4)
For𝑟 = 0.10, 𝜙 = 1.04527.
Theassetsembodiedinadatacenterhavesubstantiallydifferenteconomiclives.
We assume in Table 2 that IT equipment accounts for 68 percent of total cost.
Based on current industry assessment and accounting practices, we assume IT
hasasix-yeareconomiclife.Buildings,powerinfrastructure,coolingequipment,
andothernon-ITassetsaccountfortheremaining32percentandhavea20-year
economiclife.Foranassetwitheconomiclife 𝑁 andrequiredunleveredreturn𝑟,
definetheannualcapital-recoveryfactoras
𝑟(1+𝑟)𝑁
𝑎(𝑟,𝑁) = . (5)
(1+𝑟)𝑁 −1
Thisistheconstantannualcashflow,asafractionofinitialcapital,whosepresent
valueover 𝑁 yearsequalsonedollar.
Thematureannualoperatingcashflowrequiredfromcohort𝑡 is
𝐶𝐹 𝑡(𝑟) = 𝐵 𝑡 [0.68𝑎(𝑟,6)+0.32𝑎(𝑟,20)]. (6)
Atan𝑟 = 10%requiredunleveredreturn,thesix-yearand20-yearcapital-recovery
factorsare22.96%and11.75%,respectively.Theweightedannualcapitalcharge
istherefore19.37%ofthecapitalbase.

BrookingsPapersonEconomicActivity 28
Let 𝜇 denote the operating cash-flow margin, defined as operating cash flow
dividedbyrevenue.Matureannualrevenuerequiredfromcohort𝑡
is
𝐶𝐹 𝑡(𝑟)
|     | 𝑅𝑒𝑣 𝑡(𝑟,𝜇) | .   |     |
| --- | ---------- | --- | --- |
= (7)
𝜇
𝜇
At a 10 percent required return and a = 50% margin, mature annual revenue
equals38.74%ofthecapitalbase.
Table6reportsthecalculationbycompletioncohort.The188.3GWofcapacity
completed between 2025 and 2032 has an initial cost of approximately $8.762
trillion.11
Including the return on capital committed during construction raises
the capital base at commissioning to approximately $9.159 trillion. At a 10
percentrequiredunleveredreturn,thiscapacitymustgenerate$1.774trillionin
annualoperatingcashflowonceallcohortsareoperationalandmature.Ata50
percentoperatingcash-flowmargin,thiscorrespondstomatureannualrevenue
ofapproximately$3.549trillionby2032.Thisrepresents8.8%of2032GDPof
$40.481trillion.
Table6.CapitalandRequiredRevenuebyCompletionCohort
| Year GW | Cost Capital | Req.CF | Req.Rev. |
| ------- | ------------ | ------ | -------- |
($billions)
| 2025 13.8   | 563.9 589.4     | 114.2   | 228.4   |
| ----------- | --------------- | ------- | ------- |
| 2026 26.6   | 1,133.6 1,184.9 | 229.5   | 459.1   |
| 2027 35.8   | 1,588.8 1,660.7 | 321.7   | 643.4   |
| 2028 43.5   | 2,005.5 2,096.3 | 406.1   | 812.2   |
| 2029 21.5   | 1,029.6 1,076.2 | 208.5   | 417.0   |
| 2030 17.7   | 881.9 921.9     | 178.6   | 357.2   |
| 2031 16.1   | 835.5 873.3     | 169.2   | 338.3   |
| 2032 13.4   | 723.4 756.2     | 146.5   | 293.0   |
| Total 188.3 | 8,762.2 9,158.8 | 1,774.3 | 3,548.5 |
Notes:CapacityisbasedontheoutcomesinTable4.Reportedcompletionyearsareretained,
andthe54.0GWofundatedcapacityassumedtobecompletedby2032isallocatedequally
across2028–2032.Costis𝑄 𝑡 =0𝑐 𝑡 ×𝐾 𝑡,using$41millionperMWin2025and4percent
annualcostgrowth.Capitalis𝐵 𝑡 =𝜙×𝑄 𝑡.Requiredoperatingcashflowassumesa𝑟 =10%
unleveredreturn,asix-yearlifeforthe68percentITshare,anda20-yearlifefortheremaining
assets.Thesevaluesimply𝜙=1.04527.Requiredrevenueassumesa50percentoperating
cash-flowmargin.Figuresmaynotsumexactlybecauseofrounding.
Table 7 shows how the aggregate mature revenue requirement varies with
therequiredunleveredreturnandtheoperatingcash-flowmargin.Atthecentral
assumptions of a 10 percent return and a 50 percent margin, required annual
revenueis$3.55trillion.Theestimaterangesfrom$2.13trillionundera5percent
11Thedifferencewiththe$8.973trillionestimateinTable5isthe$565billionincostsincurred
during2025-2032fordatacentersthatwillbeoperationalafter2032minusthe$354billionincosts
thatwereincurredpriorto2025ondatacenterscompletedin2025–2032.

29 VANNIEUWERBURGH
requiredreturnanda67percentmarginto$6.55trillionundera15percentrequired
returnanda33percentmargin.
Table7.RequiredMatureAnnualRevenue
Operatingcash-flowmargin
Requiredreturn 33% 50% 67%
5% 4,333 2,860 2,134
10% 5,377 3,549 2,648
15% 6,554 4,326 3,228
Notes:Entriesarebillionsofdollarsofmatureannualrevenuerequiredfromall2025–32
completioncohorts.Foreachrequiredreturn,thecapitalbaseiscalculatedbyapplying
equation(3)tothe$8.762trillioninitialcostinTable6.ITequipmentis68percent
of cost and has a six-year economic life; other assets have a 20-year economic life.
Eachentryequalstheweightedannualcapitalchargedividedbytheindicatedoperating
cash-flowmargin.
Expressedinmarketunits,thecentralrevenuerequirementisalsowithinthe
rangeofcurrentGPU-rentaleconomics.The$3.549trillionmatureannualrevenue
requirementinTable6,spreadover188.3GWoftotalfacilitycapacity,corresponds
toapproximately$18.8millionperMW-yearoftotalfacilitypower.AtaPUEof
1.2,thesamerevenuecorrespondstoapproximately$22.6millionperMW-year
of critical IT load, or $2.58 per kWh of critical IT energy at full utilization.
UsingtheGB300NVL72configurationinAppendixA,the188.3GWbuild-out
supports roughly 1.10 million racks, or 79.3 million GPUs, implying required
revenueofabout$5.1perinstalledGPU-houratfullutilization.Thisfigureisof
asimilarmagnitudetopublishedon-demandpricesforBlackwellGPUcapacity.
Thisfigureisslightlybelowthe$6.07perGPU-hourB200rentalpricereportedby
thetransaction-basedOrnnComputePriceIndexonAugust31,2026.12
Atutilizationratesbelow100percent,therequiredbilledpricerisesmechanically:
forexample,80percentutilizationimpliesarequiredpriceofabout$6.4perbilled
GPU-hour,while70percentutilizationimpliesabout$7.3perbilledGPU-hour.
Therevenuerequirementthereforedoesnotappearimplausiblerelativetocurrent
pricingforfrontiercompute.Thecentraleconomicquestion,however,iswhether
demand is deep enough to absorb roughly 188 GW of new capacity at high
utilization, and whether providers retain sufficient pricing power for GPU-hour
pricestoremainnearcurrentlevelsascapacityexpandsandcompetitionamong
hyperscalers,cloudproviders,andAImodeldevelopersintensifies.
Forcontext,taking$100billionasa2026benchmarkforthecombinedannual
revenuesofOpenAIandAnthropic,revenueswouldneedtogrowatapproximately
81.3%peryearthrough2032toreachtherequired$3.549trillionannualrevenue.
IftheeconomiclifeofITequipmentisshorter,therevenuerequirementrises
substantially.Forexample,iftheITshareofcapitalhasathree-yearratherthan
12OrnnComputePriceIndex,https://data.ornn.com/preview,accessedSeptember1,2026.

BrookingsPapersonEconomicActivity 30
six-yeareconomiclife,whileallotherassumptionsremainunchanged,theweighted
annualcapitalchargeincreasesfrom19.37percentto31.10percentofthecapital
base.Ata10percentrequiredreturnanda50percentoperatingcash-flowmargin,
matureannualrequiredrevenuerisesfrom$3.5trilliontoabout$5.7trillion,or
from8.8percentto14.1percentof2032GDP.InGPU-hourterms,therequired
pricerisesfromabout$5.1to$8.2perinstalledGPU-houratfullutilization.
