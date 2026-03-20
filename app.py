from flask import Flask, render_template

app = Flask(__name__)

# Dados das etapas de cada módulo
MODULES = {
    "descarbonizacao": {
        "title": "Descarbonização",
        "subtitle": "Reduza emissões e construa um futuro de baixo carbono",
        "icon": "🌍",
        "color": "green",
        "intro": (
            "A descarbonização é o processo de redução sistemática das emissões de dióxido de carbono (CO₂) "
            "e outros gases de efeito estufa (GEE) resultantes de atividades humanas e empresariais. "
            "É um dos pilares fundamentais para conter o aquecimento global e alcançar os objetivos do Acordo de Paris, "
            "que busca limitar o aumento da temperatura média global a 1,5 °C acima dos níveis pré-industriais."
        ),
        "steps": [
            {
                "number": 1,
                "title": "Mapeie seu Inventário de Emissões",
                "icon": "📊",
                "description": (
                    "O primeiro passo é entender de onde vêm suas emissões. Realize um inventário completo "
                    "de gases de efeito estufa seguindo o protocolo GHG (Greenhouse Gas Protocol), "
                    "dividido em três escopos."
                ),
                "details": [
                    "Escopo 1 — Emissões diretas: combustão de combustíveis fósseis em instalações e veículos próprios.",
                    "Escopo 2 — Emissões indiretas de energia: eletricidade, vapor, calor e frio adquiridos.",
                    "Escopo 3 — Outras emissões indiretas: cadeia de fornecimento, transporte de terceiros, uso do produto.",
                    "Utilize ferramentas como o GHG Protocol Brasil ou plataformas de ESG para calcular toneladas de CO₂ equivalente (tCO₂e).",
                ],
                "tip": "Ferramentas recomendadas: GHG Protocol, SINIMA (IBAMA), CDP Disclosure.",
            },
            {
                "number": 2,
                "title": "Defina Metas de Redução Baseadas em Ciência",
                "icon": "🎯",
                "description": (
                    "Com o inventário em mãos, estabeleça metas claras, mensuráveis e alinhadas com a ciência climática. "
                    "A iniciativa Science Based Targets (SBTi) oferece metodologias reconhecidas internacionalmente."
                ),
                "details": [
                    "Adote metas de curto prazo (2030) e longo prazo (2050 — net zero).",
                    "Alinhe-se ao SBTi para validação científica das metas.",
                    "Estabeleça KPIs: intensidade de carbono por receita, por produto ou por funcionário.",
                    "Comunique as metas publicamente para engajar stakeholders e investidores.",
                ],
                "tip": "Referência: Science Based Targets initiative (SBTi) — sbti.org",
            },
            {
                "number": 3,
                "title": "Implemente Soluções de Redução",
                "icon": "⚡",
                "description": (
                    "Esta é a fase de ação. Substitua fontes de energia fóssil por renováveis, "
                    "otimize processos industriais e adote tecnologias mais limpas."
                ),
                "details": [
                    "Migre para energia elétrica proveniente de fontes renováveis (solar, eólica, hidrelétrica).",
                    "Eletrificação de frotas: substitua veículos a combustão por elétricos.",
                    "Eficiência industrial: modernize equipamentos e processos para reduzir consumo energético.",
                    "Gestão de resíduos: implante programas de economia circular e redução de desperdício.",
                    "Cadeia de suprimentos: exija relatórios de emissões de fornecedores e priorize parceiros sustentáveis.",
                ],
                "tip": "Priorize ações de alto impacto e baixo custo primeiro (quick wins).",
            },
            {
                "number": 4,
                "title": "Compense Emissões Residuais",
                "icon": "🌱",
                "description": (
                    "Para emissões que ainda não podem ser eliminadas, utilize mecanismos de compensação "
                    "enquanto trabalha para reduzi-las progressivamente."
                ),
                "details": [
                    "Adquira créditos de carbono certificados (VCS, Gold Standard, REDD+).",
                    "Invista em projetos de reflorestamento e restauração de ecossistemas.",
                    "Apoie projetos de captura e armazenamento de carbono (CCS).",
                    "Priorize compensações de alta integridade e adicionalidade verificável.",
                ],
                "tip": "Compensação é complementar à redução, não substituta. Reduza primeiro, compense o restante.",
            },
            {
                "number": 5,
                "title": "Monitore, Reporte e Melhore Continuamente",
                "icon": "📈",
                "description": (
                    "A descarbonização é uma jornada contínua. Monitore o progresso regularmente, "
                    "reporte de forma transparente e ajuste a estratégia conforme necessário."
                ),
                "details": [
                    "Publique relatórios anuais de sustentabilidade (GRI, TCFD, CDP).",
                    "Realize auditorias externas para validar os dados de emissões.",
                    "Revise e atualize as metas à medida que novas tecnologias surgem.",
                    "Engaje colaboradores em programas internos de sustentabilidade.",
                    "Compartilhe boas práticas com o setor e a cadeia de valor.",
                ],
                "tip": "Frameworks de reporte: GRI Standards, TCFD, CDP, SASB.",
            },
        ],
    },
    "eficiencia-energetica": {
        "title": "Eficiência Energética",
        "subtitle": "Faça mais com menos energia — economize e preserve o planeta",
        "icon": "💡",
        "color": "yellow",
        "intro": (
            "Eficiência energética consiste em obter o mesmo resultado produtivo ou de conforto "
            "utilizando a menor quantidade de energia possível. Não se trata de abrir mão de desempenho, "
            "mas de otimizar o uso dos recursos energéticos disponíveis, reduzindo custos operacionais, "
            "emissões de carbono e a dependência de fontes não renováveis."
        ),
        "steps": [
            {
                "number": 1,
                "title": "Realize um Diagnóstico Energético",
                "icon": "🔍",
                "description": (
                    "Antes de agir, é necessário conhecer o perfil de consumo energético da sua organização "
                    "ou residência. O diagnóstico energético mapeia onde, como e quanto de energia é consumida."
                ),
                "details": [
                    "Colete histórico de contas de energia dos últimos 12 meses.",
                    "Identifique os principais equipamentos e sistemas consumidores (HVAC, iluminação, motores).",
                    "Realize medições com analisadores de energia para dados precisos.",
                    "Calcule o Índice de Eficiência Energética (IEE) atual da instalação.",
                    "Identifique desperdícios: equipamentos em standby, vazamentos de ar comprimido, iluminação desnecessária.",
                ],
                "tip": "Contrate um auditor energético certificado pela ABESCO ou ANEEL para diagnósticos mais precisos.",
            },
            {
                "number": 2,
                "title": "Estabeleça Metas e Prioridades",
                "icon": "📋",
                "description": (
                    "Com o diagnóstico em mãos, defina metas de redução de consumo e priorize as ações "
                    "com maior retorno sobre investimento (ROI) e impacto ambiental."
                ),
                "details": [
                    "Defina metas percentuais de redução: ex. 15% em 12 meses, 30% em 3 anos.",
                    "Calcule o payback de cada medida de eficiência energética.",
                    "Priorize ações com payback inferior a 2 anos (quick wins).",
                    "Crie um plano de ação com responsáveis, prazos e orçamentos definidos.",
                    "Estabeleça uma linha de base (baseline) para medir o progresso.",
                ],
                "tip": "Use a metodologia ISO 50001 como referência para sistemas de gestão de energia.",
            },
            {
                "number": 3,
                "title": "Modernize Sistemas e Equipamentos",
                "icon": "🔧",
                "description": (
                    "A substituição de equipamentos obsoletos por tecnologias mais eficientes é uma das "
                    "medidas de maior impacto na redução do consumo energético."
                ),
                "details": [
                    "Iluminação: substitua lâmpadas incandescentes e fluorescentes por LED (economia de até 80%).",
                    "Climatização: instale sistemas de ar-condicionado com inverter e alta eficiência (Procel A).",
                    "Motores elétricos: substitua por modelos de alto rendimento (IE3 ou IE4).",
                    "Equipamentos industriais: adote variadores de frequência (VFDs) para controle de motores.",
                    "Isolamento térmico: melhore o envelope da edificação para reduzir carga de climatização.",
                ],
                "tip": "Consulte o Programa Brasileiro de Etiquetagem (PBE) do INMETRO para escolher equipamentos eficientes.",
            },
            {
                "number": 4,
                "title": "Implante Fontes de Energia Renovável",
                "icon": "☀️",
                "description": (
                    "Complementar a eficiência energética com geração própria de energia renovável "
                    "reduz ainda mais a dependência da rede elétrica e as emissões associadas."
                ),
                "details": [
                    "Energia solar fotovoltaica: instale painéis solares para geração própria (payback médio de 4-7 anos).",
                    "Energia solar térmica: aquecimento de água com coletores solares.",
                    "Biomassa: utilize resíduos orgânicos para geração de energia em processos industriais.",
                    "Explore o mercado livre de energia para contratar energia 100% renovável.",
                    "Avalie o armazenamento de energia com baterias para otimizar o autoconsumo.",
                ],
                "tip": "A ANEEL regulamenta a microgeração e minigeração distribuída no Brasil (Resolução 482/2012 e Lei 14.300/2022).",
            },
            {
                "number": 5,
                "title": "Automatize e Monitore em Tempo Real",
                "icon": "🤖",
                "description": (
                    "Sistemas de automação e monitoramento permitem identificar desperdícios em tempo real "
                    "e otimizar o consumo de forma contínua e inteligente."
                ),
                "details": [
                    "Implante sistemas de gestão de energia (SGEE/EMS) com dashboards em tempo real.",
                    "Use sensores IoT para monitorar consumo por equipamento ou área.",
                    "Automatize o controle de iluminação com sensores de presença e luz natural.",
                    "Implante Building Management Systems (BMS) para edificações comerciais.",
                    "Utilize inteligência artificial para prever e otimizar padrões de consumo.",
                ],
                "tip": "Plataformas como Siemens Desigo, Schneider EcoStruxure e soluções nacionais como Engie e Neoenergia oferecem soluções de monitoramento.",
            },
            {
                "number": 6,
                "title": "Engaje Pessoas e Consolide a Cultura",
                "icon": "👥",
                "description": (
                    "Tecnologia sem mudança de comportamento tem impacto limitado. "
                    "O engajamento das pessoas é fundamental para consolidar ganhos de eficiência energética."
                ),
                "details": [
                    "Treine colaboradores sobre boas práticas de uso racional de energia.",
                    "Crie campanhas internas de conscientização (apagar luzes, desligar equipamentos).",
                    "Estabeleça comitês de energia com representantes de diferentes áreas.",
                    "Implante programas de incentivo e reconhecimento para equipes que atingem metas.",
                    "Compartilhe resultados mensalmente para manter o engajamento.",
                ],
                "tip": "Programas de eficiência energética com engajamento humano alcançam até 20% a mais de economia.",
            },
        ],
    },
    "performance-sustentavel": {
        "title": "Performance Sustentável",
        "subtitle": "Integre sustentabilidade ao coração da estratégia empresarial",
        "icon": "🏆",
        "color": "blue",
        "intro": (
            "Performance sustentável é a capacidade de uma organização gerar valor econômico de forma consistente "
            "ao longo do tempo, integrando critérios ambientais, sociais e de governança (ESG) à sua estratégia central. "
            "Vai além da conformidade regulatória: é sobre criar vantagem competitiva, atrair investimentos, "
            "engajar talentos e construir resiliência frente às mudanças climáticas e sociais."
        ),
        "steps": [
            {
                "number": 1,
                "title": "Avalie a Maturidade ESG da Organização",
                "icon": "🔎",
                "description": (
                    "O ponto de partida é entender onde a organização está em relação às melhores práticas "
                    "de sustentabilidade. Uma avaliação de maturidade ESG mapeia lacunas e oportunidades."
                ),
                "details": [
                    "Realize uma análise de materialidade para identificar os temas ESG mais relevantes para o negócio.",
                    "Avalie o desempenho atual em critérios ambientais, sociais e de governança.",
                    "Faça benchmarking com pares do setor e líderes globais em sustentabilidade.",
                    "Identifique riscos físicos e de transição relacionados às mudanças climáticas (TCFD).",
                    "Consulte stakeholders: investidores, clientes, colaboradores, comunidade e reguladores.",
                ],
                "tip": "Frameworks de referência: GRI, SASB, TCFD, UN SDGs (ODS), ISO 26000.",
            },
            {
                "number": 2,
                "title": "Integre ESG à Estratégia de Negócios",
                "icon": "🗺️",
                "description": (
                    "Sustentabilidade não pode ser um departamento isolado. Deve estar integrada "
                    "ao planejamento estratégico, às decisões de investimento e ao modelo de negócios."
                ),
                "details": [
                    "Inclua metas ESG no planejamento estratégico de longo prazo (5-10 anos).",
                    "Vincule remuneração variável de executivos a indicadores de sustentabilidade.",
                    "Integre critérios ESG nas decisões de M&A, capex e desenvolvimento de produtos.",
                    "Adote o conceito de Valor Compartilhado: gere lucro enquanto resolve problemas sociais e ambientais.",
                    "Desenvolva produtos e serviços sustentáveis como diferencial competitivo.",
                ],
                "tip": "Empresas com ESG integrado à estratégia apresentam retorno total ao acionista 2,6x maior (McKinsey, 2023).",
            },
            {
                "number": 3,
                "title": "Defina e Monitore KPIs de Sustentabilidade",
                "icon": "📊",
                "description": (
                    "O que não se mede não se gerencia. Defina indicadores-chave de desempenho (KPIs) "
                    "claros para cada pilar ESG e monitore-os com a mesma rigorosidade dos indicadores financeiros."
                ),
                "details": [
                    "Ambiental: emissões de GEE (tCO₂e), consumo de energia (GJ), água (m³), resíduos (ton), biodiversidade.",
                    "Social: diversidade e inclusão (%), acidentes de trabalho (taxa), satisfação de colaboradores (eNPS), impacto comunitário.",
                    "Governança: composição do conselho, políticas anticorrupção, transparência fiscal, gestão de riscos.",
                    "Implante um sistema de coleta e reporte de dados ESG (software de ESG management).",
                    "Revise os KPIs anualmente para garantir relevância e alinhamento com as metas globais.",
                ],
                "tip": "Plataformas de ESG: Workiva, Enablon, Sphera, IBM Envizi, Ecovadis.",
            },
            {
                "number": 4,
                "title": "Construa uma Cadeia de Valor Sustentável",
                "icon": "🔗",
                "description": (
                    "A performance sustentável vai além dos muros da empresa. "
                    "Envolve transformar toda a cadeia de valor — fornecedores, distribuidores e clientes — "
                    "em parceiros de sustentabilidade."
                ),
                "details": [
                    "Implante critérios ESG na seleção e avaliação de fornecedores.",
                    "Realize due diligence socioambiental na cadeia de suprimentos.",
                    "Desenvolva fornecedores locais e de pequeno porte com capacitação em sustentabilidade.",
                    "Adote princípios de economia circular: reduzir, reutilizar, reciclar e regenerar.",
                    "Implante programas de logística reversa para produtos ao fim da vida útil.",
                ],
                "tip": "O Escopo 3 do GHG Protocol representa em média 70% das emissões totais de uma empresa — a cadeia de valor é essencial.",
            },
            {
                "number": 5,
                "title": "Comunique e Reporte com Transparência",
                "icon": "📣",
                "description": (
                    "A comunicação transparente dos resultados ESG é fundamental para construir credibilidade, "
                    "atrair investimentos responsáveis e fortalecer a reputação da marca."
                ),
                "details": [
                    "Publique relatório anual de sustentabilidade seguindo o padrão GRI ou ISSB.",
                    "Responda ao questionário CDP (Carbon Disclosure Project) anualmente.",
                    "Adote o padrão TCFD para divulgação de riscos e oportunidades climáticas.",
                    "Evite o greenwashing: comunique apenas o que pode ser comprovado com dados.",
                    "Engaje investidores ESG e fundos de impacto com relatórios de qualidade.",
                ],
                "tip": "A partir de 2025, a CSRD (Corporate Sustainability Reporting Directive) torna o reporte ESG obrigatório na Europa, impactando empresas globais.",
            },
            {
                "number": 6,
                "title": "Inove e Lidere a Transição Sustentável",
                "icon": "🚀",
                "description": (
                    "Empresas líderes em sustentabilidade não apenas se adaptam — elas lideram a transformação "
                    "do mercado, criando novos modelos de negócio e influenciando políticas públicas."
                ),
                "details": [
                    "Invista em P&D de tecnologias limpas e soluções de baixo carbono.",
                    "Participe de iniciativas setoriais e coalizões climáticas (ex: We Mean Business, WBCSD).",
                    "Engaje-se em políticas públicas para acelerar a transição energética.",
                    "Desenvolva parcerias público-privadas para projetos de impacto socioambiental.",
                    "Inspire e capacite outras empresas, especialmente PMEs, a adotarem práticas sustentáveis.",
                ],
                "tip": "Liderança em sustentabilidade é um diferencial competitivo crescente: 85% dos consumidores preferem marcas sustentáveis (Nielsen, 2023).",
            },
        ],
    },
}


@app.route("/")
def index():
    return render_template("index.html", modules=MODULES)


@app.route("/modulo/<module_key>")
def module(module_key):
    mod = MODULES.get(module_key)
    if not mod:
        return render_template("404.html"), 404
    return render_template("module.html", module=mod, module_key=module_key, modules=MODULES)


@app.route("/modulo/<module_key>/passo/<int:step_number>")
def step(module_key, step_number):
    mod = MODULES.get(module_key)
    if not mod:
        return render_template("404.html"), 404
    steps = mod["steps"]
    if step_number < 1 or step_number > len(steps):
        return render_template("404.html"), 404
    current_step = steps[step_number - 1]
    prev_step = steps[step_number - 2] if step_number > 1 else None
    next_step = steps[step_number] if step_number < len(steps) else None
    return render_template(
        "step.html",
        module=mod,
        module_key=module_key,
        step=current_step,
        step_number=step_number,
        total_steps=len(steps),
        prev_step=prev_step,
        next_step=next_step,
        modules=MODULES,
    )


@app.route("/glossario")
def glossario():
    return render_template("glossario.html", modules=MODULES)


@app.route("/sobre")
def sobre():
    return render_template("sobre.html", modules=MODULES)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)