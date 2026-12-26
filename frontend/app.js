const API_URL = "http://127.0.0.1:8000"

async function buscarSaldo() {
    const elementoSaldo = document.getElementById("saldo")

    try {
        const resposta = await fetch(`${API_URL}/saldo`)

        if (!resposta.ok) {
            throw new Error(`Erro HTTP: ${resposta.status}`)
        }

        const dados = await resposta.json()

        elementoSaldo.textContent = dados.saldo.toLocaleString("pt-BR", {
            style: "currency",
            currency: "BRL",
        });
    } catch (erro) {
        console.error("Falha ao buscar saldo", erro)
        elementoSaldo.textContent = "Erro ao carregar"
    }

}

async function buscarBalanco() {
    const elementoBalancoEntrada = document.getElementById("balanco-entradas")
    const elementoBalancoSaida = document.getElementById("balanco-saidas")

    try {
        const resposta = await fetch(`${API_URL}/balanco`)

        if (!resposta.ok) {
            throw new Error(`Erro HTTP: ${resposta.status}`)
        }

        const dados = await resposta.json()

        elementoBalancoEntrada.textContent = Number(dados.entradas).toLocaleString("pt-BR", {
            style: "currency",
            currency: "BRL",
        });
        elementoBalancoSaida.textContent = Number(dados.saidas).toLocaleString("pt-BR", {
            style: "currency",
            currency: "BRL",
        });
    } catch (erro) {
        console.error("Falha ao buscar balanço", erro)
        elementoBalancoEntrada.textContent = "Erro ao carregar"
        elementoBalancoSaida.textContent = "Erro ao carregar"
    }

}

async function buscarTransacoes() {
    const lista = document.getElementById("lista-transacoes")

    try {
        const resposta = await fetch(`${API_URL}/transacoes`)

        if (!resposta.ok) {
            throw new Error(`Erro HTTP: ${resposta.status}`)
        }

        const dados = await resposta.json()
        lista.innerHTML = ""

        dados.transacoes.forEach((transacao) => {

            const id = transacao[0]
            const descricao = transacao[1]
            const valor = transacao[2]
            const tipo = transacao[3]
            const categoria = transacao[4]

            const valorFormatado = valor.toLocaleString("pt-BR", {
                style: "currency",
                currency: "BRL",
            });

            const item = document.createElement("li")
            item.textContent = `[#${id}] ${descricao} - ${tipo} - ${categoria}: ${valorFormatado}`
            lista.appendChild(item)
        });
    } catch (erro) {
        console.error("Falha ao buscar transações", erro)
        lista.innerHTML = "<li>Erro ao carregar transações</li>"
    }
}


const form = document.getElementById("form-transacao")

form.addEventListener("submit", async (evento) => {
    evento.preventDefault()

    const descricao = document.getElementById("descricao").value
    const valor = Number(document.getElementById("valor").value)
    const tipo = document.getElementById("tipo").value
    const categoria = document.getElementById("categoria").value

    const novaTransacao = {
        descricao: descricao,
        valor: valor,
        tipo: tipo,
        categoria: categoria,
    };

    try {
        const resposta = await fetch(`${API_URL}/transacoes`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(novaTransacao),
        });

        if (!resposta.ok) {
            throw new Error(`Erro HTTP: ${resposta.status}`);
        }

        form.reset();
        await buscarSaldo();
        await buscarTransacoes();
    } catch (erro) {
        console.error("Falha ao criar transação:", erro);
    }

})

const deleteForm = document.getElementById("form-delete-transacao")

deleteForm.addEventListener("submit", async (evento) => {
    evento.preventDefault()

    const transacaoID = Number(document.getElementById("delete").value)

    try {
        const resposta = await fetch(`${API_URL}/transacoes/${transacaoID}`, {
            method: "DELETE"
        })

        if (!resposta.ok) {
            throw new Error(`Erro HTTP: ${resposta.status}`)
        }
        deleteForm.reset()
        await buscarSaldo()
        await buscarTransacoes()
    } catch (erro) {
        console.error("Falha ao deletar transação:", erro);
    }

})



buscarSaldo()
buscarBalanco()
buscarTransacoes()