import pytest
from app import app, db, User

@pytest.fixture
def client():
    """Fixture que configura o app para modo de teste"""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['WTF_CSRF_ENABLED'] = False
    
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.drop_all()

# ── TESTE 1: CADASTRO DE NOVO USUÁRIO ──
def test_cadastro_sucesso(client):
    """Valida se um novo usuário pode se cadastrar com sucesso"""
    response = client.post('/cadastro', data={
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'password123',
        'password_confirm': 'password123'
    }, follow_redirects=True)
    
    # Verifica se a mensagem de sucesso aparece (usando string decodificada)
    data = response.data.decode('utf-8')
    assert 'Conta criada com sucesso' in data
    
    # Verifica se o usuário foi salvo no banco de dados
    with app.app_context():
        user = User.query.filter_by(username='testuser').first()
        assert user is not None
        assert user.email == 'test@example.com'
        assert user.password != 'password123'

def test_cadastro_usuario_duplicado(client):
    """Valida se o sistema rejeita cadastro com usuário duplicado"""
    client.post('/cadastro', data={
        'username': 'duplicado',
        'email': 'first@example.com',
        'password': 'pass123',
        'password_confirm': 'pass123'
    })
    
    response = client.post('/cadastro', data={
        'username': 'duplicado',
        'email': 'second@example.com',
        'password': 'pass123',
        'password_confirm': 'pass123'
    }, follow_redirects=True)
    
    data = response.data.decode('utf-8')
    assert 'Este usuário já existe' in data

def test_cadastro_senhas_nao_coincidem(client):
    """Valida se o sistema rejeita quando as senhas não coincidem"""
    response = client.post('/cadastro', data={
        'username': 'newuser',
        'email': 'new@example.com',
        'password': 'password123',
        'password_confirm': 'password456'
    }, follow_redirects=True)
    
    data = response.data.decode('utf-8')
    assert 'As senhas não coincidem' in data

# ── TESTE 2: LOGIN DE USUÁRIO ──
def test_login_sucesso(client):
    """Valida se um usuário cadastrado consegue fazer login"""
    with app.app_context():
        user = User(username='loginuser', email='login@test.com')
        user.set_password('secret123')
        db.session.add(user)
        db.session.commit()

    response = client.post('/login', data={
        'username': 'loginuser',
        'password': 'secret123'
    }, follow_redirects=True)

    data = response.data.decode('utf-8')
    assert 'Bem-vindo, loginuser' in data
    assert response.status_code == 200

def test_login_usuario_nao_existe(client):
    """Valida se o sistema rejeita login com usuário inexistente"""
    response = client.post('/login', data={
        'username': 'naoexiste',
        'password': 'qualquersenha'
    }, follow_redirects=True)

    data = response.data.decode('utf-8')
    assert 'Login inválido' in data

# ── TESTE 3: LOGOUT DE USUÁRIO ──
def test_logout_sucesso(client):
    """Valida se um usuário logado consegue fazer logout"""
    with app.app_context():
        user = User(username='logoutuser', email='logout@test.com')
        user.set_password('pass123')
        db.session.add(user)
        db.session.commit()

    client.post('/login', data={'username': 'logoutuser', 'password': 'pass123'})

    response = client.get('/logout', follow_redirects=True)

    data = response.data

    string = "Você foi desconectado"
    bytes_string = string.encode("utf-8")
    assert bytes_string in data
    assert response.status_code == 200

# ── TESTE 4: PROTEÇÃO DE ROTAS ──
def test_rotas_protegidas_sem_login(client):
    """Valida se as rotas protegidas redirecionam para login quando não autenticado"""
    response = client.get('/modulo/descarbonizacao', follow_redirects=True)
    data = response.data.decode('utf-8')
    assert 'Entrar no GuiaSustentável' in data or 'login' in data.lower()
