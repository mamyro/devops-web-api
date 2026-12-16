{{- define "devops-web-api.fullname" -}}
{{- .Release.Name -}}
{{- end -}}
{{- define "devops-web-api.selectorLabels" -}}
app.kubernetes.io/name: {{ .Chart.Name }}
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end -}}
