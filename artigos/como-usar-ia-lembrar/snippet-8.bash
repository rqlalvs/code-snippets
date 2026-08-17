python emit.py \
 - type investigation \
 - title "Consumer parado - fila acumulando 40k mensagens" \
 - app "my-payment-service" \
 - summary "Consumer parou após deploy por misconfiguration no timeout do KVS. Reiniciar não resolveu - necessário ajustar KVSTIMEOUT_MS para 3000 e fazer redeploy." \
 - tags "kvs,timeout,consumer,deploy,misconfiguration" \
 - body "…"