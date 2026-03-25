import os
from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Configurações
app.config['SECRET_KEY'] = 'sua_chave_secreta_super_segura_2025'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///usuarios.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar extensões
db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Por favor, faça login para acessar esta página.'

# ── MODELO DE USUÁRIO ──
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

    def set_password(self, password):
        self.password = generate_password_hash(password, method='pbkdf2:sha256')

    def check_password(self, password):
        return check_password_hash(self.password, password)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ── DADOS DOS MÓDULOS ──
MODULES = {
    "descarbonizacao": {
        "title": "Descarbonização",
        "subtitle": "Reduza emissões e construa um futuro de baixo carbono",
        "icon": "🌍",
        "color": "green",
        "intro": (
            "A descarbonização é o processo de redução sistemática das emissões de dióxido de carbono (CO₂) "
            "e outros gases de efeito estufa (GEE) resultantes de atividades humanas e empresariais. "
            "É um dos pilares fundamentais para conter o aquecimento global e alcançar os objetivos do Acordo de Paris."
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
            "mas de otimizar o uso dos recursos energéticos disponíveis."
        ),
        "steps": [
            {
                "number": 1,
                "title": "Realize um Diagnóstico Energético",
                "icon": "🔍",
                "description": (
                    "Antes de agir, é necessário conhecer o perfil de consumo energético da sua organização. "
                    "O diagnóstico energético mapeia onde, como e quanto de energia é consumida."
                ),
                "details": [
                    "Colete histórico de contas de energia dos últimos 12 meses.",
                    "Identifique os principais equipamentos e sistemas consumidores (HVAC, iluminação, motores).",
                    "Realize medições com analisadores de energia para dados precisos.",
                    "Calcule o Índice de Eficiência Energética (IEE) atual da instalação.",
                    "Identifique desperdícios: equipamentos em standby, vazamentos de ar comprimido.",
                ],
                "tip": "Contrate um auditor energético certificado pela ABESCO ou ANEEL.",
            },
            {
                "number": 2,
                "title": "Estabeleça Metas e Prioridades",
                "icon": "📋",
                "description": (
                    "Com o diagnóstico em mãos, defina metas de redução e priorize as ações "
                    "com maior retorno sobre investimento (ROI)."
                ),
                "details": [
                    "Defina metas percentuais de redução: ex. 15% em 12 meses, 30% em 3 anos.",
                    "Calcule o payback de cada medida de eficiência energética.",
                    "Priorize ações com payback inferior a 2 anos (quick wins).",
                    "Crie um plano de ação com responsáveis, prazos e orçamentos definidos.",
                    "Estabeleça uma linha de base (baseline) para medir o progresso.",
                ],
                "tip": "Use a metodologia ISO 50001 como referência.",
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
                    "Iluminação: substitua por LED (economia de até 80%).",
                    "Climatização: instale sistemas com inverter e alta eficiência (Procel A).",
                    "Motores elétricos: substitua por modelos de alto rendimento (IE3 ou IE4).",
                    "Equipamentos industriais: adote variadores de frequência (VFDs).",
                    "Isolamento térmico: melhore o envelope da edificação.",
                ],
                "tip": "Consulte o Programa Brasileiro de Etiquetagem (PBE) do INMETRO.",
            },
            {
                "number": 4,
                "title": "Implante Fontes de Energia Renovável",
                "icon": "☀️",
                "description": (
                    "Complementar a eficiência com geração própria de energia renovável "
                    "reduz ainda mais a dependência da rede elétrica."
                ),
                "details": [
                    "Energia solar fotovoltaica: instale painéis solares (payback médio de 4-7 anos).",
                    "Energia solar térmica: aquecimento de água com coletores solares.",
                    "Biomassa: utilize resíduos orgânicos para geração de energia.",
                    "Explore o mercado livre de energia para contratar energia 100% renovável.",
                    "Avalie o armazenamento de energia com baterias.",
                ],
                "tip": "A ANEEL regulamenta a microgeração distribuída (Resolução 482/2012).",
            },
            {
                "number": 5,
                "title": "Automatize e Monitore em Tempo Real",
                "icon": "🤖",
                "description": (
                    "Sistemas de automação permitem identificar desperdícios em tempo real "
                    "e otimizar o consumo de forma contínua."
                ),
                "details": [
                    "Implante sistemas de gestão de energia (SGEE/EMS) com dashboards.",
                    "Use sensores IoT para monitorar consumo por equipamento.",
                    "Automatize o controle de iluminação com sensores de presença.",
                    "Implante Building Management Systems (BMS) para edificações.",
                    "Utilize inteligência artificial para otimizar padrões de consumo.",
                ],
                "tip": "Plataformas: Siemens Desigo, Schneider EcoStruxure.",
            },
            {
                "number": 6,
                "title": "Engaje Pessoas e Consolide a Cultura",
                "icon": "👥",
                "description": (
                    "Tecnologia sem mudança de comportamento tem impacto limitado. "
                    "O engajamento das pessoas é fundamental para consolidar ganhos."
                ),
                "details": [
                    "Treine colaboradores sobre boas práticas de uso racional de energia.",
                    "Crie campanhas internas de conscientização.",
                    "Estabeleça comitês de energia com representantes de diferentes áreas.",
                    "Implante programas de incentivo e reconhecimento.",
                    "Compartilhe resultados mensalmente.",
                ],
                "tip": "Programas com engajamento humano alcançam até 20% a mais de economia.",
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
            "ao longo do tempo, integrando critérios ambientais, sociais e de governança (ESG)."
        ),
        "steps": [
            {
                "number": 1,
                "title": "Avalie a Maturidade ESG da Organização",
                "icon": "🔎",
                "description": (
                    "O ponto de partida é entender onde a organização está em relação às melhores práticas "
                    "de sustentabilidade."
                ),
                "details": [
                    "Realize uma análise de materialidade para identificar temas ESG relevantes.",
                    "Avalie o desempenho atual em critérios ambientais, sociais e de governança.",
                    "Faça benchmarking com pares do setor e líderes globais.",
                    "Identifique riscos físicos e de transição relacionados às mudanças climáticas.",
                    "Consulte stakeholders: investidores, clientes, colaboradores, comunidade.",
                ],
                "tip": "Frameworks: GRI, SASB, TCFD, UN SDGs, ISO 26000.",
            },
            {
                "number": 2,
                "title": "Integre ESG à Estratégia de Negócios",
                "icon": "🗺️",
                "description": (
                    "Sustentabilidade deve estar integrada ao planejamento estratégico, "
                    "às decisões de investimento e ao modelo de negócios."
                ),
                "details": [
                    "Inclua metas ESG no planejamento estratégico de longo prazo (5-10 anos).",
                    "Vincule remuneração variável de executivos a indicadores de sustentabilidade.",
                    "Integre critérios ESG nas decisões de M&A, capex e desenvolvimento de produtos.",
                    "Adote o conceito de Valor Compartilhado.",
                    "Desenvolva produtos e serviços sustentáveis como diferencial competitivo.",
                ],
                "tip": "Empresas com ESG integrado apresentam retorno 2,6x maior.",
            },
            {
                "number": 3,
                "title": "Defina e Monitore KPIs de Sustentabilidade",
                "icon": "📊",
                "description": (
                    "O que não se mede não se gerencia. Defina indicadores-chave claros "
                    "para cada pilar ESG."
                ),
                "details": [
                    "Ambiental: emissões de GEE, consumo de energia, água, resíduos, biodiversidade.",
                    "Social: diversidade, acidentes de trabalho, satisfação de colaboradores.",
                    "Governança: composição do conselho, políticas anticorrupção, transparência fiscal.",
                    "Implante um sistema de coleta e reporte de dados ESG.",
                    "Revise os KPIs anualmente.",
                ],
                "tip": "Plataformas: Workiva, Enablon, Sphera, IBM Envizi.",
            },
            {
                "number": 4,
                "title": "Construa uma Cadeia de Valor Sustentável",
                "icon": "🔗",
                "description": (
                    "A performance sustentável vai além dos muros da empresa. "
                    "Envolve transformar toda a cadeia de valor em parceiros de sustentabilidade."
                ),
                "details": [
                    "Implante critérios ESG na seleção e avaliação de fornecedores.",
                    "Realize due diligence socioambiental na cadeia de suprimentos.",
                    "Desenvolva fornecedores locais com capacitação em sustentabilidade.",
                    "Adote princípios de economia circular.",
                    "Implante programas de logística reversa.",
                ],
                "tip": "O Escopo 3 representa em média 70% das emissões totais.",
            },
            {
                "number": 5,
                "title": "Comunique e Reporte com Transparência",
                "icon": "📣",
                "description": (
                    "A comunicação transparente dos resultados ESG é fundamental para construir credibilidade "
                    "e atrair investimentos responsáveis."
                ),
                "details": [
                    "Publique relatório anual de sustentabilidade (GRI ou ISSB).",
                    "Responda ao questionário CDP anualmente.",
                    "Adote o padrão TCFD para divulgação de riscos climáticos.",
                    "Evite o greenwashing: comunique apenas o que pode ser comprovado.",
                    "Engaje investidores ESG e fundos de impacto.",
                ],
                "tip": "A partir de 2025, CSRD torna o reporte ESG obrigatório na Europa.",
            },
            {
                "number": 6,
                "title": "Inove e Lidere a Transição Sustentável",
                "icon": "🚀",
                "description": (
                    "Empresas líderes não apenas se adaptam — elas lideram a transformação "
                    "do mercado."
                ),
                "details": [
                    "Invista em P&D de tecnologias limpas e soluções de baixo carbono.",
                    "Participe de iniciativas setoriais e coalizões climáticas.",
                    "Engaje-se em políticas públicas para acelerar a transição energética.",
                    "Desenvolva parcerias público-privadas para projetos de impacto.",
                    "Inspire e capacite outras empresas a adotarem práticas sustentáveis.",
                ],
                "tip": "85% dos consumidores preferem marcas sustentáveis.",
            },
        ],
    },
}

# ── ROTAS DE AUTENTICAÇÃO ──

@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        password_confirm = request.form.get('password_confirm')

        if not username or not email or not password:
            flash('Todos os campos são obrigatórios!', category='error')
            return redirect(url_for('cadastro'))

        if password != password_confirm:
            flash('As senhas não coincidem!', category='error')
            return redirect(url_for('cadastro'))

        user_exists = User.query.filter_by(username=username).first()
        email_exists = User.query.filter_by(email=email).first()

        if user_exists:
            flash('Este usuário já existe!', category='error')
        elif email_exists:
            flash('Este email já está cadastrado!', category='error')
        else:
            new_user = User(username=username, email=email)
            new_user.set_password(password)
            db.session.add(new_user)
            db.session.commit()
            flash('✓ Conta criada com sucesso! Faça login.', category='success')
            return redirect(url_for('login'))

    return render_template('cadastro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            flash(f'✓ Bem-vindo, {username}!', category='success')
            return redirect(url_for('index'))
        else:
            flash('❌ Login inválido. Verifique usuário e senha.', category='error')

    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Você foi desconectado.', category='info')
    return redirect(url_for('index'))

# ── ROTAS PRINCIPAIS ──

@app.route('/')
def index():
    return render_template('index.html', modules=MODULES)

@app.route('/modulo/<module_key>')
@login_required
def module(module_key):
    mod = MODULES.get(module_key)
    if not mod:
        return render_template('404.html'), 404
    return render_template('module.html', module=mod, module_key=module_key, modules=MODULES)

@app.route('/modulo/<module_key>/passo/<int:step_number>')
@login_required
def step(module_key, step_number):
    mod = MODULES.get(module_key)
    if not mod:
        return render_template('404.html'), 404
    steps = mod['steps']
    if step_number < 1 or step_number > len(steps):
        return render_template('404.html'), 404
    current_step = steps[step_number - 1]
    prev_step = steps[step_number - 2] if step_number > 1 else None
    next_step = steps[step_number] if step_number < len(steps) else None
    return render_template(
        'step.html',
        module=mod,
        module_key=module_key,
        step=current_step,
        step_number=step_number,
        total_steps=len(steps),
        prev_step=prev_step,
        next_step=next_step,
        modules=MODULES,
    )

@app.route('/glossario')
@login_required
def glossario():
    return render_template('glossario.html', modules=MODULES)

@app.route('/sobre')
def sobre():
    return render_template('sobre.html', modules=MODULES)

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

# ── INICIALIZAÇÃO ──

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
