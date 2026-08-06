# 🚀 API RESTful com Node.js

API moderna e escalável construída com Node.js, Express e TypeScript.

## ✨ Funcionalidades

- **Autenticação JWT**: Sistema seguro de autenticação
- **CRUD Completo**: Operações de Create, Read, Update, Delete
- **Validação de Dados**: Zod ou Joi para validação
- **Documentação**: Swagger/OpenAPI integrado
- **Testes**: Jest com alta cobertura de testes
- **Rate Limiting**: Proteção contra abuso
- **Logging**: Winston para logs estruturados

## 🛠️ Stack Tecnológico

- **Runtime**: Node.js 18+
- **Framework**: Express.js
- **Linguagem**: TypeScript
- **Banco de Dados**: PostgreSQL / MongoDB
- **ORM**: Prisma / Mongoose
- **Autenticação**: JWT + bcrypt
- **Testes**: Jest + Supertest
- **Deploy**: Docker + AWS/GCP

## 📁 Estrutura do Projeto

```
api-rest-node/
├── src/
│   ├── controllers/    # Lógica dos endpoints
│   ├── models/         # Modelos de dados
│   ├── middleware/     # Middlewares (auth, validation)
│   ├── routes/         # Definição de rotas
│   ├── config/         # Configurações
│   └── index.ts        # Entry point
├── tests/              # Testes automatizados
├── prisma/             # Schema do banco (se usar Prisma)
└── README.md           # Documentação
```

## 🚀 Quick Start

### Instalação

```bash
npm install
```

### Variáveis de Ambiente

Crie um arquivo `.env`:

```env
PORT=3000
DATABASE_URL=postgresql://user:password@localhost:5432/dbname
JWT_SECRET=your-secret-key
NODE_ENV=development
```

### Rodar em Dev

```bash
npm run dev
```

### Build para Produção

```bash
npm run build
npm start
```

## 📝 Endpoints Principais

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/auth/register` | Registrar usuário |
| POST | `/api/auth/login` | Login |
| GET | `/api/users` | Listar usuários |
| GET | `/api/users/:id` | Obter usuário |
| PUT | `/api/users/:id` | Atualizar usuário |
| DELETE | `/api/users/:id` | Deletar usuário |

## 🧪 Testes

```bash
npm test
npm run test:coverage
```

## 📄 Licença

MIT License

---

**Ideal para demonstrar habilidades backend modernas!** 🎯
