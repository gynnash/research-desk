'use strict';

(() => {
  const byId = (id) => document.getElementById(id);
  const buttons = new Map(Array.from(document.querySelectorAll('button[data-action]'),
    (button) => [button.dataset.action, button]));
  const labels = {
    ready: '已就绪', needs_login: '待授权', needs_repository: '待连接仓库',
    needs_workflow_scope: '待补充授权',
    idle: '待配置', checking: '正在校验', saving: '保存中', unsaved: '待保存',
    running: '处理中', blocked: '需要处理', needs_setup: '待设置',
    not_ready: '待准备', unavailable: '暂不可用', failed: '需要处理', error: '需要处理',
    missing_tool: '待安装',
  };
  const actionLabels = {
    check: '正在刷新向导状态…', chatgpt_login: '等待 ChatGPT 授权', github_login: '等待 GitHub 授权',
    github_workflow_auth: '等待 GitHub 补充授权',
    github_create: '创建私有 GitHub 仓库', create_schedule: '正在配置定时研究',
    confirmation_open: '正在打开选题确认页…',
    obsidian_sync: '更新阅读库', obsidian_open: '打开 Vault 管理器',
    save_topics: '正在保存研究方向',
    x_tracker_recheck: '正在复查已归档的 X 帖子…',
  };
  const problemStates = new Set(['blocked', 'failed', 'error']);
  const defaultSchedule = {weekdays: [1], time: '09:00', timezone: 'Asia/Shanghai'};
  const weekdayNames = ['周一', '周二', '周三', '周四', '周五', '周六', '周日'];
  const maxTopics = 8;
  const maxTopicLength = 80;
  const topicInput = byId('topic-input');
  const topicTags = byId('topic-tags');
  const xTrackerInput = byId('x-tracker-input');
  const xTrackerAccounts = byId('x-tracker-accounts');
  const xTrackerScheduled = byId('x-tracker-scheduled');
  const scheduleEditor = byId('schedule-editor');
  const scheduleDays = Array.from(scheduleEditor.querySelectorAll('input[name="weekday"]'));
  const scheduleClock = byId('schedule-clock');
  const scheduleZone = byId('schedule-zone');
  const githubAuthorizationWindow = byId('github-auth-window');
  const viewPanels = Array.from(document.querySelectorAll('[data-view-panel]'));
  const viewLinks = Array.from(document.querySelectorAll('[data-view]'));
  const viewCopy = {
    overview: ['设置总览', '完成基础配置后，研究会按计划运行，结果自动整理到你的仓库。', 'WORKSPACE SETUP'],
    topics: ['研究方向', '选择每轮研究关注的主题；保存后，下次定时研究会使用这份列表。', 'RESEARCH TOPICS'],
    accounts: ['账号连接', '分别检查 ChatGPT 会员授权与 GitHub 仓库权限。', 'CONNECTED ACCOUNTS'],
    schedule: ['定时研究', '选择这台 Mac 执行研究的日期、时间和时区。', 'RESEARCH SCHEDULE'],
    'x-tracker': ['X 账号跟踪', '按需跟踪公开账号，并复查已经归档的旧帖。', 'OPTIONAL EXTENSION'],
    obsidian: ['Obsidian 阅读库', '在独立 Vault 阅读从 GitHub 同步的研究资料。', 'OPTIONAL EXTENSION'],
    help: ['每轮研究会保存什么', '了解研究资料的处理步骤和保存位置。', 'ABOUT YOUR RESEARCH'],
  };
  const noticeViews = {
    save_topics: 'topics', chatgpt_login: 'accounts', github_login: 'accounts',
    github_workflow_auth: 'accounts', github_create: 'accounts', create_schedule: 'schedule',
    obsidian_choose_path: 'obsidian', obsidian_sync: 'obsidian', obsidian_open: 'obsidian',
  };
  let snapshot = null;
  let loadingStatus = null;
  let requestedAction = null;
  let connectionIssue = '';
  let actionIssue = '';
  let savedTopics = null;
  let draftTopics = [];
  let topicsEdited = false;
  let topicEntryOpen = false;
  let pendingTopics = null;
  let xTrackerBase = null;
  let xTrackerDraft = null;
  let xTrackerSaving = false;
  let scheduleEdited = false;
  let scheduleEditorOpen = false;
  let pendingSchedule = null;
  let previewKey = '';
  let previewTimer;
  let announcementFade;
  let chatgptAuthorizationTab = null;
  let navigationQueued = false;
  let entryCheckPending = true;

  function setText(id, value) {
    const element = byId(id);
    if (element.textContent !== value) element.textContent = value;
  }

  function setVisible(id, visible) {
    byId(id).hidden = !visible;
  }

  function valueOf(value) {
    return typeof value === 'string' ? value.trim() : '';
  }

  function setButton(action, visible, label) {
    const button = buttons.get(action);
    button.hidden = !visible;
    if (label && button.textContent !== label) button.textContent = label;
  }

  function externalLink(id, href) {
    const element = byId(id);
    element.hidden = !href;
    if (href) element.href = href;
    else element.removeAttribute('href');
  }

  function httpsUrl(value, accepts) {
    try {
      const url = new URL(value);
      return url.protocol === 'https:' && !url.username && !url.password && !url.port && accepts(url)
        ? url.href : '';
    } catch {
      return '';
    }
  }

  function githubPage(value) {
    return httpsUrl(value, ({hostname, pathname}) => hostname === 'github.com' && !pathname.startsWith('/login'));
  }

  function githubRepositoryUrl(repository) {
    return /^[A-Za-z0-9][A-Za-z0-9-]{0,38}\/(?!\.{1,2}$)[A-Za-z0-9_.-]{1,100}$/.test(repository)
      ? `https://github.com/${repository}` : '';
  }

  function setSection(name, data, readyLabel) {
    if (!data) return;
    const badge = byId(`${name}-state`);
    const status = requestedAction === 'check' && ['setup', 'chatgpt', 'github', 'deployment', 'obsidian'].includes(name)
      ? 'checking' : data.state;
    setStatus(badge, status, (status === 'ready' && readyLabel) || labels[status] || '等待检查');
    if (valueOf(data.message)) setText(`${name}-message`, data.message);
  }

  function setStatus(element, state, label) {
    element.dataset.state = Object.hasOwn(labels, state) ? state : '';
    element.textContent = label || labels[element.dataset.state] || '等待检查';
  }

  function mirrorStatus(targetId, sourceId) {
    const source = byId(sourceId);
    setStatus(byId(targetId), source.dataset.state, source.textContent);
  }

  function queueNavigationRender() {
    if (navigationQueued) return;
    navigationQueued = true;
    queueMicrotask(() => {
      navigationQueued = false;
      renderNavigation();
    });
  }

  function currentView() {
    const requested = window.location.hash.slice(1);
    return Object.hasOwn(viewCopy, requested) ? requested : 'overview';
  }

  function selectView({focus = false} = {}) {
    const view = currentView();
    for (const panel of viewPanels) panel.hidden = panel.dataset.viewPanel !== view;
    for (const link of viewLinks) {
      link.classList.toggle('active', link.dataset.view === view);
      if (link.dataset.view === view) link.setAttribute('aria-current', 'page');
      else link.removeAttribute('aria-current');
    }
    const [title, lead, eyebrow] = viewCopy[view];
    setText('page-title', title === '设置总览' ? '设置你的研究工作台' : title);
    setText('page-lead', lead);
    setText('page-eyebrow', eyebrow);
    setText('breadcrumb-current', title);
    document.title = `${title} · ResearchDesk`;
    if (focus) {
      window.scrollTo(0, 0);
      byId('page-title').focus({preventScroll: true});
    }
  }

  function isBusy() {
    return Boolean(requestedAction || snapshot?.operation);
  }

  function topicsFromSetup(setup) {
    if (Array.isArray(setup.topics)) {
      return setup.topics.filter((topic) => valueOf(topic?.id) && valueOf(topic?.name))
        .map(({id, name}) => ({id, name}));
    }
    const id = valueOf(setup.topic);
    return id ? [{id, name: id === 'agent_memory' ? 'Agent Memory' : id}] : null;
  }

  function normalizeTopicName(value) {
    return valueOf(value).normalize('NFKC').replace(/\s+/gu, ' ').trim();
  }

  function sameTopics(actual, expected, saved = false) {
    return actual.length === expected.length && actual.every(({id, name}, index) => {
      const other = expected[index];
      const sameName = saved ? normalizeTopicName(name).toLowerCase() === normalizeTopicName(other.name).toLowerCase()
        : name === other.name;
      return sameName && (id === other.id || (saved && !other.id));
    });
  }

  function topicError(message) {
    setText('topic-error', message);
    setVisible('topic-error', Boolean(message));
  }

  function renderTopicTags() {
    topicTags.replaceChildren(...draftTopics.map(({name}, index) => {
      const tag = document.createElement('li');
      tag.className = 'topic-tag';
      tag.textContent = name;
      const remove = document.createElement('button');
      remove.className = 'topic-remove';
      remove.type = 'button';
      remove.textContent = '×';
      remove.setAttribute('aria-label', `移除研究方向 ${name}`);
      remove.addEventListener('click', () => {
        draftTopics.splice(index, 1);
        topicsEdited = true;
        topicError(draftTopics.length ? '' : '请至少添加一个研究方向。');
        renderTopicTags();
        renderTopicControls();
        const next = topicTags.children[Math.min(index, draftTopics.length - 1)];
        (next?.firstElementChild || (topicEntryOpen ? topicInput : byId('topic-toggle'))).focus();
      });
      tag.append(remove);
      return tag;
    }));
  }

  function reconcileTopics(setup) {
    const actual = topicsFromSetup(setup);
    if (!actual) return;
    savedTopics = actual;
    if (pendingTopics && requestedAction !== 'save_topics' && !snapshot.operation) {
      const notice = snapshot.notice;
      const confirmed = notice?.action === 'save_topics' && notice.state === 'ready';
      const failed = problemStates.has(notice?.state) && (!notice.action || notice.action === 'save_topics');
      if (!failed && (confirmed || sameTopics(actual, pendingTopics, true))) {
        topicsEdited = false;
        topicEntryOpen = Boolean(valueOf(topicInput.value));
      }
      pendingTopics = null;
    }
    if (!topicsEdited && !sameTopics(actual, draftTopics)) {
      draftTopics = actual.slice();
      renderTopicTags();
    }
  }

  function renderTopicControls() {
    const available = savedTopics !== null;
    const saving = Boolean(pendingTopics) || requestedAction === 'save_topics' || snapshot?.operation?.action === 'save_topics';
    const hasInput = topicEntryOpen && Boolean(valueOf(topicInput.value));
    const changed = available && !sameTopics(savedTopics, draftTopics);
    if (byId('setup-state').dataset.state !== 'checking') {
      if (saving) setStatus(byId('setup-state'), 'saving');
      else if (changed) setStatus(byId('setup-state'), 'unsaved');
    }
    setVisible('topic-editor', available);
    setVisible('topic-entry', topicEntryOpen);
    setVisible('topic-save', available && (changed || hasInput));
    const toggle = byId('topic-toggle');
    toggle.setAttribute('aria-expanded', String(topicEntryOpen));
    setText('topic-toggle', topicEntryOpen ? '收起' : '添加方向');
    toggle.disabled = saving;
    byId('topic-editor').setAttribute('aria-busy', String(saving));
    topicInput.disabled = saving;
    byId('topic-add').disabled = saving || !hasInput;
    byId('topic-save').disabled = !snapshot?.csrf || isBusy() || saving
      || !(hasInput || (draftTopics.length > 0 && changed));
    for (const tag of topicTags.children) tag.firstElementChild.disabled = saving;
    queueNavigationRender();
  }

  function addTopic() {
    const name = normalizeTopicName(topicInput.value);
    if (!name) return false;
    if (Array.from(name).length > maxTopicLength || !/[\p{L}\p{N}]/u.test(name) || /\p{C}/u.test(topicInput.value)) {
      topicError('研究方向名称须包含文字或数字，长度为 1 至 80 字符。');
      return false;
    }
    if (draftTopics.some((topic) => normalizeTopicName(topic.name).toLowerCase() === name.toLowerCase())) {
      topicError('这个研究方向已经添加。');
      return false;
    }
    if (draftTopics.length >= maxTopics) {
      topicError('最多可添加 8 个研究方向。');
      return false;
    }
    draftTopics.push({name});
    topicsEdited = true;
    topicInput.value = '';
    topicError('');
    renderTopicTags();
    renderTopicControls();
    return true;
  }

  function xUsername(value) {
    const username = valueOf(value).replace(/^@/, '');
    return /^[A-Za-z0-9_]{1,15}$/.test(username) ? username.toLowerCase() : '';
  }

  function xTrackerChanged() {
    return Boolean(xTrackerDraft && (xTrackerDraft.scheduled !== xTrackerBase.scheduled
      || xTrackerDraft.accounts.join(',') !== xTrackerBase.accounts.join(',')));
  }

  function xTrackerFeedback(message, isError = false) {
    setText('x-tracker-feedback', message);
    setVisible('x-tracker-feedback', Boolean(message));
    byId('x-tracker-feedback').classList.toggle('field-error', isError);
  }

  function renderXTrackerAccounts() {
    xTrackerAccounts.replaceChildren(...xTrackerDraft.accounts.map((username, index) => {
      const tag = document.createElement('li');
      tag.className = 'topic-tag';
      tag.textContent = `@${username}`;
      const remove = document.createElement('button');
      remove.type = 'button';
      remove.className = 'topic-remove';
      remove.textContent = '×';
      remove.setAttribute('aria-label', `移除 @${username}`);
      remove.addEventListener('click', () => {
        xTrackerDraft.accounts.splice(index, 1);
        if (!xTrackerDraft.accounts.length) xTrackerDraft.scheduled = false;
        xTrackerFeedback('');
        renderXTrackerAccounts();
        renderXTracker();
        const next = xTrackerAccounts.children[Math.min(index, xTrackerDraft.accounts.length - 1)];
        (next?.firstElementChild || xTrackerInput).focus();
      });
      tag.append(remove);
      return tag;
    }));
  }

  function resetXTrackerDraft(settings) {
    xTrackerBase = settings;
    xTrackerDraft = {accounts: settings.accounts.slice(), scheduled: settings.scheduled};
    renderXTrackerAccounts();
  }

  function renderXTracker() {
    const settings = snapshot?.x_tracker;
    const configured = Boolean(settings?.accounts?.length);
    const available = Boolean(settings?.revision);
    const error = valueOf(settings?.error);
    if (available && !xTrackerSaving && !xTrackerChanged() && xTrackerBase?.revision !== settings.revision) {
      resetXTrackerDraft(settings);
    }
    const changed = xTrackerChanged();
    const conflict = available && changed && xTrackerBase.revision !== settings.revision;
    const rechecking = (snapshot?.operation?.action || requestedAction) === 'x_tracker_recheck';
    const state = error || conflict ? 'blocked' : xTrackerSaving ? 'saving' : rechecking ? 'running'
      : changed ? 'unsaved' : configured ? 'ready' : available ? 'idle' : '';
    setSection('x-tracker', {state}, '已配置');
    if (conflict && !error) setText('x-tracker-state', '配置有更新');
    else if (rechecking && !error) setText('x-tracker-state', '复查中');
    setText('x-tracker-config-error', error);
    setVisible('x-tracker-config-error', Boolean(error));
    setVisible('x-tracker-editor', Boolean(xTrackerDraft));
    renderXTrackerRecheck(configured);
    if (!xTrackerDraft) {
      queueNavigationRender();
      return;
    }
    const hasInput = Boolean(valueOf(xTrackerInput.value));
    xTrackerInput.disabled = xTrackerSaving;
    xTrackerScheduled.checked = xTrackerDraft.scheduled;
    xTrackerScheduled.disabled = xTrackerSaving || !xTrackerDraft.accounts.length;
    byId('x-tracker-add').disabled = xTrackerSaving || !hasInput;
    byId('x-tracker-save').disabled = xTrackerSaving || !available || !changed || conflict;
    setVisible('x-tracker-reload', conflict);
    byId('x-tracker-reload').disabled = xTrackerSaving;
    byId('x-tracker-editor').setAttribute('aria-busy', String(xTrackerSaving));
    for (const tag of xTrackerAccounts.children) tag.firstElementChild.disabled = xTrackerSaving;
    queueNavigationRender();
  }

  function renderXTrackerRecheck(configured) {
    const action = 'x_tracker_recheck';
    const active = (snapshot?.operation?.action || requestedAction) === action;
    const result = !active && snapshot?.x_tracker_recheck;
    let message = '';
    if (active) {
      message = valueOf(snapshot?.operation?.message) || actionLabels[action];
    } else if (result?.status === 'skipped') {
      message = result.reason === 'no_accounts' ? '尚未保存跟踪账号，已跳过复查。' : '没有可复查的归档旧帖。';
    } else if (result) {
      const headings = {complete: '复查完成。', partial: '部分复查失败。', error: '复查失败。'};
      const errors = {
        missing_token: '请先在本机配置 X API 令牌。',
        unsafe_token_file: '请检查本机 X API 令牌文件和权限。',
        invalid_bearer_token: '请检查 X API 令牌格式。',
        authentication_failed: '请检查 X API 令牌是否有效。',
        access_denied: '请检查 X API 的读取权限。',
        credits_required: 'X API 余额不足。',
        rate_or_quota_limit: '已达到 X API 用量限制。',
        network_error: '连接 X API 失败。',
        local_archive_error: '无法读取或更新本机 X 归档。',
      };
      const details = (result.collection_errors || []).map((code) => errors[code] || 'X 帖子复查请求未完成。');
      const counts = Number.isInteger(result.checked_posts)
        ? `已检查 ${result.checked_posts} 条，更新 ${result.updated_posts} 条，移除 ${result.removed_posts} 条。` : '';
      message = [headings[result.status], counts, result.message, ...new Set(details)].join('');
    }
    buttons.get(action).disabled = isBusy() || !snapshot?.csrf || !configured || xTrackerSaving;
    setText('x-tracker-recheck-result', message);
    setVisible('x-tracker-recheck-result', Boolean(message));
    byId('x-tracker-recheck-result').classList.toggle('field-error',
      result?.status === 'partial' || result?.status === 'error' || result?.state === 'blocked');
  }

  function addXTrackerInput() {
    const username = xUsername(xTrackerInput.value);
    if (!username) {
      xTrackerFeedback('X 用户名须由 1 至 15 个字母、数字或下划线组成。', true);
      return;
    }
    if (xTrackerDraft.accounts.includes(username)) {
      xTrackerFeedback(`已添加 @${username}。`, true);
      return;
    }
    if (xTrackerDraft.accounts.length >= 20) {
      xTrackerFeedback('最多可跟踪 20 个 X 账号。', true);
      return;
    }
    xTrackerDraft.accounts.push(username);
    xTrackerInput.value = '';
    xTrackerFeedback(`已将 @${username} 加入待保存列表。`);
    renderXTrackerAccounts();
    renderXTracker();
  }

  async function saveXTracker() {
    if (byId('x-tracker-save').disabled) return;
    xTrackerSaving = true;
    xTrackerFeedback('正在保存 X 账号…');
    renderXTracker();
    try {
      const response = await fetch('/api/x-tracker', {
        method: 'POST',
        headers: {'Content-Type': 'application/json', 'X-ResearchDesk-CSRF': snapshot.csrf},
        body: JSON.stringify({...xTrackerDraft, revision: xTrackerBase.revision}),
      }).catch(() => null);
      const saved = await response?.json().catch(() => null);
      if (!response?.ok || !saved) throw new Error(valueOf(saved?.error) || '暂时无法连接本机向导，请重试。');
      resetXTrackerDraft(saved);
      xTrackerFeedback('已保存 X 账号配置。');
    } catch (error) {
      xTrackerFeedback(error.message, true);
    } finally {
      if (loadingStatus) await loadingStatus;
      await refresh();
      xTrackerSaving = false;
      renderXTracker();
    }
  }

  function scheduleFromSetup(setup) {
    const weekly = setup.weekly;
    if (!Array.isArray(weekly?.weekdays) || !weekly.weekdays.length || !weekly.time || !weekly.timezone) {
      return defaultSchedule;
    }
    return {weekdays: weekly.weekdays.slice().sort((a, b) => a - b), time: weekly.time, timezone: weekly.timezone};
  }

  function scheduleDraft() {
    return {
      weekdays: scheduleDays.filter(({checked}) => checked).map(({value}) => Number(value)),
      time: scheduleClock.value,
      timezone: valueOf(scheduleZone.value),
    };
  }

  function sameSchedule(first, second) {
    return first.time === second.time && first.timezone === second.timezone
      && first.weekdays.join(',') === second.weekdays.join(',');
  }

  function scheduleError(message) {
    setText('schedule-error', message);
    setVisible('schedule-error', Boolean(message));
  }

  function describeSchedule({weekdays, time, timezone}) {
    const days = weekdays.map((weekday) => weekdayNames[weekday - 1]).join('、');
    const zone = timezone === 'Asia/Shanghai' ? '北京时间' : timezone;
    return `每${days} ${time}（${zone}）`;
  }

  function reconcileSchedule(actual, deployed) {
    if (pendingSchedule && requestedAction !== 'create_schedule' && !snapshot.operation) {
      const confirmed = snapshot.notice?.action === 'create_schedule' && snapshot.notice.state === 'ready';
      if (deployed && (confirmed || sameSchedule(actual, pendingSchedule))) {
        scheduleEdited = false;
        scheduleEditorOpen = false;
        scheduleError('');
      }
      pendingSchedule = null;
    }
    if (!scheduleEdited && !sameSchedule(actual, scheduleDraft())) {
      for (const input of scheduleDays) input.checked = actual.weekdays.includes(Number(input.value));
      scheduleClock.value = actual.time;
      scheduleZone.value = actual.timezone;
    }
  }

  function renderScheduleControls() {
    const {setup = {}, chatgpt = {}, github = {}, deployment = {}, operation} = snapshot || {};
    const actual = scheduleFromSetup(setup);
    const ready = deployment.state === 'ready';
    const checking = deployment.state === 'checking' || requestedAction === 'check';
    const accountsReady = chatgpt.state === 'ready' && github.state === 'ready';
    const workflowReady = github.workflow_scope === true;
    const canCreate = setup.state === 'ready' && accountsReady && workflowReady;
    const saving = Boolean(pendingSchedule) || requestedAction === 'create_schedule' || operation?.action === 'create_schedule';
    if (byId('deployment-state').dataset.state !== 'checking') {
      if (saving) setStatus(byId('deployment-state'), 'running', '正在配置');
      else if (ready && scheduleEdited && !sameSchedule(actual, scheduleDraft())) {
        setStatus(byId('deployment-state'), 'unsaved');
      }
    }
    const editing = !checking && (!ready || scheduleEditorOpen);
    setVisible('schedule-editor', editing);
    setVisible('schedule-edit', ready && !editing);
    setVisible('schedule-cancel', ready && editing);
    byId('schedule-edit').disabled = isBusy();
    byId('schedule-edit').setAttribute('aria-expanded', String(editing));
    byId('schedule-cancel').disabled = saving;
    for (const input of [...scheduleDays, scheduleClock, scheduleZone]) input.disabled = saving;
    scheduleEditor.setAttribute('aria-busy', String(saving));
    setText('schedule-submit', ready || setup.automation ? '保存修改' : '创建定时研究');
    byId('schedule-submit').disabled = !snapshot?.csrf || !canCreate || isBusy() || saving
      || deployment.state === 'running' || (ready && sameSchedule(actual, scheduleDraft()));
    setVisible('schedule-connection-hint', !accountsReady || !workflowReady);
    let connectionHint = '连接 ChatGPT 和 GitHub 后可创建。';
    if (github.workflow_scope === false) {
      connectionHint = '请在「连接账号」中补充 GitHub 工作流授权。';
    } else if (accountsReady && !workflowReady) {
      connectionHint = '请确认 GitHub 工作流权限后再创建日程。';
    }
    setText('schedule-connection-hint', connectionHint);
    renderSchedulePreview(editing && Boolean(snapshot));
    queueNavigationRender();
  }

  function renderSchedulePreview(visible) {
    const weekly = scheduleDraft();
    const error = visible ? validateSchedule(weekly) : '';
    if (!visible || error) {
      window.clearTimeout(previewTimer);
      previewKey = '';
      setText('schedule-preview-summary', error);
      setText('schedule-preview-next', '');
      return;
    }
    const params = new URLSearchParams({
      weekdays: weekly.weekdays.join(','), time: weekly.time, timezone: weekly.timezone,
    });
    const key = `${params}/${Math.floor(Date.now() / 60000)}`;
    if (key === previewKey) return;
    previewKey = key;
    window.clearTimeout(previewTimer);
    setText('schedule-preview-summary', describeSchedule(weekly));
    setText('schedule-preview-next', '正在计算下一次运行时间…');
    previewTimer = window.setTimeout(async () => {
      try {
        const response = await fetch(`/api/schedule-preview?${params}`, {cache: 'no-store'});
        const result = await response.json();
        if (key !== previewKey) return;
        if (response.status === 400 && valueOf(result.error)) {
          setText('schedule-preview-next', result.error);
          return;
        }
        if (!response.ok) throw new Error('schedule preview');
        const date = new Intl.DateTimeFormat('zh-CN', {
          timeZone: weekly.timezone, month: 'numeric', day: 'numeric', weekday: 'short',
          hour: '2-digit', minute: '2-digit', hourCycle: 'h23',
        }).format(new Date(result.next_run));
        setText('schedule-preview-next', `下一次预计运行：${date}`);
      } catch {
        if (key === previewKey) setText('schedule-preview-next', '暂时无法预览下一次运行时间。');
      }
    }, 180);
  }

  function validateSchedule({weekdays, time, timezone}) {
    if (!weekdays.length) return '至少选择一个运行日。';
    if (!/^(?:[01]\d|2[0-3]):[0-5]\d$/.test(time)) return '请输入有效的时间（HH:MM）。';
    try {
      if (!/^[A-Za-z][A-Za-z0-9_.+-]*(?:\/[A-Za-z0-9_.+-]+)*$/.test(timezone)) throw new RangeError();
      new Intl.DateTimeFormat('zh-CN', {timeZone: timezone});
    } catch {
      return '请选择或输入有效的 IANA 时区，例如 Asia/Shanghai。';
    }
    return '';
  }

  function populateTimezones() {
    const common = ['Asia/Shanghai', 'UTC', 'Asia/Hong_Kong', 'Asia/Singapore', 'Asia/Tokyo',
      'Europe/London', 'Europe/Paris', 'America/New_York', 'America/Los_Angeles'];
    const supported = typeof Intl.supportedValuesOf === 'function' ? Intl.supportedValuesOf('timeZone') : [];
    for (const timezone of new Set([...common, ...supported])) {
      const option = document.createElement('option');
      option.value = timezone;
      byId('schedule-zones').append(option);
    }
  }

  function takeChatgptAuthorizationTab() {
    const tab = chatgptAuthorizationTab;
    chatgptAuthorizationTab = null;
    try {
      return tab && !tab.closed && tab.location.href === 'about:blank' ? tab : null;
    } catch {
      return null;
    }
  }

  function renderAccounts(chatgpt, github, operation) {
    const checking = operation?.action === 'check' || requestedAction === 'check';
    const chatgptRunning = operation?.action === 'chatgpt_login' ? operation : null;
    const chatgptLink = httpsUrl(chatgptRunning?.url || chatgpt.url, ({hostname}) => (
      hostname === 'chatgpt.com' || hostname === 'openai.com' || hostname.endsWith('.openai.com')
    ));
    if (chatgptAuthorizationTab && chatgptRunning?.url && chatgptLink) {
      takeChatgptAuthorizationTab()?.location.replace(chatgptLink);
    }
    const chatgptLogin = ['needs_login', 'not_ready', 'blocked', 'failed', 'error'].includes(chatgpt.state);
    setButton('chatgpt_login', chatgptLogin);
    externalLink('chatgpt-auth-url', chatgptLink);
    setVisible('chatgpt-actions', chatgptLogin || chatgptLink);

    const repo = valueOf(github.repository);
    const repositoryUrl = githubRepositoryUrl(repo);
    setText('github-repository', repo);
    externalLink('github-repository', repositoryUrl);
    setVisible('github-repository-row', Boolean(repo && repositoryUrl));
    const githubRunning = ['github_login', 'github_workflow_auth', 'github_create'].includes(operation?.action)
      ? operation : null;
    const code = [githubRunning?.user_code, githubRunning?.device_code, githubRunning?.code]
      .find((item) => /^[A-Z0-9]{4}-[A-Z0-9]{4}$/.test(valueOf(item)));
    setText('github-device-code', valueOf(code));
    setVisible('github-device', Boolean(code));

    const githubLogin = github.state === 'needs_login' || github.code === 'github_login_required';
    const needsWorkflowScope = !githubLogin && github.workflow_scope === false;
    const scopeMessage = valueOf(github.workflow_scope_message);
    const githubCreate = github.can_create === true && (github.state !== 'ready' || github.private === false);
    const toolUrl = httpsUrl(github.url, ({hostname}) => hostname === 'cli.github.com' || hostname === 'git-scm.com');
    const fixUrl = github.state === 'missing_tool' ? toolUrl
      : problemStates.has(github.state) ? githubPage(github.url) : '';
    const showLogin = githubLogin && !code && githubRunning?.action !== 'github_create' && !checking;
    const showWorkflowAuth = needsWorkflowScope && !code && !checking;
    const showCreate = githubCreate && github.workflow_scope === true && !githubRunning && !checking;
    setButton('github_login', showLogin, githubRunning ? '正在获取设备码…' : '登录 GitHub');
    setButton('github_workflow_auth', showWorkflowAuth,
      githubRunning?.action === 'github_workflow_auth' ? '正在获取设备码…' : '补充授权');
    setButton('github_create', showCreate);
    setText('github-fix-link', toolUrl ? '查看安装说明 ↗' : '打开 GitHub 检查 ↗');
    externalLink('github-fix-link', fixUrl);
    setText('github-workflow-detail', scopeMessage || '创建或修改定时研究需要 GitHub 工作流权限（workflow）。');
    setVisible('github-workflow-detail', !checking && !githubLogin && (needsWorkflowScope || scopeMessage));
    setVisible('github-create-detail', showCreate);
    setVisible('github-connect-detail', github.state === 'needs_repository' && !githubCreate);
    setVisible('github-actions', showLogin || showWorkflowAuth || showCreate || fixUrl);
    byId('account-cards').classList.toggle('is-compact', chatgpt.state === 'ready' && github.state === 'ready'
      && github.workflow_scope === true && !chatgptLink && !code && !showLogin && !githubCreate && !fixUrl);
    return repositoryUrl;
  }

  function renderDeployment(setup, github, deployment, repositoryUrl) {
    const deployed = deployment.state === 'ready';
    const actual = scheduleFromSetup(setup);
    reconcileSchedule(actual, deployed);
    setSection('deployment', deployment, '已设置');
    setVisible('deployment-message', !deployed && (deployment.state !== 'needs_setup' || setup.automation));
    setVisible('schedule-current', deployed);
    setText('schedule-time', describeSchedule(actual));

    const actionsUrl = repositoryUrl ? `${repositoryUrl}/actions` : '';
    const failed = problemStates.has(deployment.state);
    const deploymentUrl = deployed && actionsUrl ? `${actionsUrl}/workflows/researchdesk-manual.yml`
      : failed ? actionsUrl : '';
    const diagnosticUrl = failed && repositoryUrl ? httpsUrl(deployment.url, ({hostname, pathname}) => {
      const repoPath = new URL(repositoryUrl).pathname.toLowerCase();
      const path = pathname.toLowerCase();
      return hostname === 'github.com' && path.startsWith(`${repoPath}/`)
        && /^\/(?:settings(?:\/actions|\/branches)?|tree\/main|actions\/(?:runs\/\d+|workflows\/[a-z0-9_.-]+))\/?$/
          .test(path.slice(repoPath.length));
    }) : '';
    setVisible('public-repository-notice', github.private === false);
    setText('deployment-url', deployed ? 'GitHub Action' : '检查 GitHub Actions ↗');
    externalLink('deployment-url', deploymentUrl);
    externalLink('deployment-diagnostic-url', diagnosticUrl);
    externalLink('github-actions-guide-link', actionsUrl);
    setVisible('schedule-result', deployed || Boolean(deploymentUrl));
    setVisible('deployment-actions', deployed || Boolean(deploymentUrl));
  }

  function renderObsidian(obsidian, github) {
    const path = typeof obsidian.path === 'string' ? obsidian.path : '';
    const ready = obsidian.state === 'ready';
    const canChoosePath = obsidian.can_choose_path === true;
    const canSync = github.state === 'ready' && obsidian.can_sync !== false;
    const canOpen = obsidian.can_open === true || (ready && obsidian.can_open !== false && obsidian.installed !== false);
    const showDownload = obsidian.installed === false;
    setSection('obsidian', obsidian, '阅读库就绪');
    setText('obsidian-path', path);
    setVisible('obsidian-path-row', Boolean(path));
    setButton('obsidian_choose_path', canChoosePath);
    setVisible('obsidian-path-hint', canChoosePath && Boolean(path));
    setButton('obsidian_sync', canSync, ready ? '从 GitHub 更新资料' : '准备阅读库');
    setButton('obsidian_open', canOpen);
    setVisible('obsidian-download', showDownload);
    setVisible('obsidian-first-open', ready && Boolean(path));
    setVisible('obsidian-actions', canSync || canOpen || showDownload);
  }

  function renderNavigation() {
    const setup = snapshot?.setup || {};
    const deployment = snapshot?.deployment || {};
    const obsidian = snapshot?.obsidian || {};
    const accountStates = [byId('chatgpt-state').dataset.state, byId('github-state').dataset.state];
    let accountState = 'idle';
    if (accountStates.includes('checking')) accountState = 'checking';
    else if (accountStates.every((state) => state === 'ready')) accountState = 'ready';
    else if (accountStates.some((state) => problemStates.has(state))) accountState = 'blocked';
    else if (accountStates.includes('needs_login')) accountState = 'needs_login';
    else if (accountStates.includes('needs_workflow_scope')) accountState = 'needs_workflow_scope';
    else if (accountStates.includes('needs_repository')) accountState = 'needs_repository';
    const accountLabel = accountState === 'ready' ? '已连接' : labels[accountState];

    mirrorStatus('nav-topics-state', 'setup-state');
    setStatus(byId('nav-accounts-state'), accountState, accountLabel);
    mirrorStatus('nav-schedule-state', 'deployment-state');
    mirrorStatus('nav-x-tracker-state', 'x-tracker-state');
    mirrorStatus('nav-obsidian-state', 'obsidian-state');
    mirrorStatus('overview-setup-state', 'setup-state');
    setStatus(byId('overview-accounts-state'), accountState, accountLabel);
    mirrorStatus('overview-deployment-state', 'deployment-state');
    mirrorStatus('overview-confirmation-state', 'confirmation-state');
    mirrorStatus('overview-x-tracker-state', 'x-tracker-state');
    mirrorStatus('overview-obsidian-state', 'obsidian-state');

    const topics = topicsFromSetup(setup);
    setText('overview-setup-summary', topics?.length
      ? topics.map(({name}) => name).join(' · ') : valueOf(setup.message) || '选择每轮研究关注的主题。');
    setText('overview-accounts-summary', snapshot
      ? `ChatGPT：${byId('chatgpt-state').textContent} · GitHub：${byId('github-state').textContent}`
      : '正在读取账号连接状态…');
    const deploymentChecking = byId('deployment-state').dataset.state === 'checking';
    setText('overview-deployment-summary', deploymentChecking ? '正在校验当前日程…'
      : deployment.state === 'ready' ? describeSchedule(scheduleFromSetup(setup))
        : valueOf(deployment.message) || '连接账号后选择运行时间。');
    setText('overview-confirmation-summary', deploymentChecking ? '日程校验完成后可打开确认页。'
      : deployment.state === 'ready' ? '可以打开独立确认页，查看待确认选题。'
        : '定时研究就绪后可打开确认页。');
    const xSettings = snapshot?.x_tracker;
    setText('overview-x-tracker-summary', xSettings?.accounts?.length
      ? `已保存 ${xSettings.accounts.length} 个账号${xSettings.scheduled ? '，随日程采集新帖' : ''}。`
      : valueOf(xSettings?.error) || '按需跟踪公开账号的新帖。');
    setText('overview-obsidian-summary', valueOf(obsidian.message) || '在独立 Vault 阅读同步的资料。');

    const basicNames = ['setup', 'chatgpt', 'github', 'deployment'];
    const basicStates = basicNames.map((name) => byId(`${name}-state`).dataset.state);
    const checked = basicStates.filter((state) => state && state !== 'checking' && state !== 'idle').length;
    const ready = basicNames.filter((name) => snapshot?.[name]?.state === 'ready'
      && (name !== 'github' || snapshot.github.workflow_scope !== false)).length;
    const checking = requestedAction === 'check' || snapshot?.operation?.action === 'check'
      || (!snapshot && !connectionIssue);
    const banner = byId('overview-check-banner');
    banner.dataset.state = connectionIssue ? 'error' : checking ? 'checking' : ready === 4 ? 'ready' : 'action';
    banner.setAttribute('aria-busy', String(checking));
    setText('overview-progress-label', checking ? `校验进度 ${checked} / 4` : `已就绪 ${ready} / 4`);
    const progress = byId('overview-progress-fill');
    progress.style.width = `${(checking ? checked : ready) * 25}%`;
    progress.parentElement.setAttribute('aria-valuenow', String(checking ? checked : ready));
    if (connectionIssue) {
      setText('overview-banner-title', '暂时无法读取设置状态');
      setText('overview-banner-copy', connectionIssue);
    } else if (checking) {
      setText('overview-banner-title', '正在检查连接和授权');
      const pending = ['setup', 'chatgpt', 'github', 'deployment']
        .filter((name) => byId(`${name}-state`).dataset.state === 'checking')
        .map((name) => ({setup: '研究方向', chatgpt: 'ChatGPT', github: 'GitHub', deployment: '定时研究'})[name]);
      setText('overview-banner-copy', pending.length
        ? `正在校验${pending.join('、')}；每项完成后立即更新。`
        : byId('obsidian-state').dataset.state === 'checking'
          ? '基础设置已完成，正在校验 Obsidian 阅读库…' : '正在整理校验结果…');
    } else if (ready === 4) {
      setText('overview-banner-title', '基础设置已就绪');
      const drafts = [byId('setup-state'), byId('deployment-state')]
        .filter((badge) => badge.dataset.state === 'unsaved').length;
      setText('overview-banner-copy', drafts
        ? `当前配置已生效，另有 ${drafts} 项修改尚未保存。`
        : '研究方向、账号连接与定时研究均已完成校验。');
    } else {
      setText('overview-banner-title', '还有设置需要完成');
      setText('overview-banner-copy', `已有 ${ready} 项就绪，请打开待处理的设置项继续。`);
    }
    const confirmationNav = byId('confirmation-nav-button');
    const confirmationAvailable = deployment.state === 'ready' && !isBusy();
    confirmationNav.disabled = !confirmationAvailable;
    confirmationNav.title = confirmationAvailable ? '打开独立的选题确认页' : '定时研究就绪后可打开';
    setText('confirmation-nav-hint', confirmationAvailable
      ? '打开独立的选题确认页。' : '定时研究就绪后可打开。');
  }

  function render() {
    if (chatgptAuthorizationTab && requestedAction !== 'chatgpt_login'
        && (snapshot || actionIssue) && snapshot?.operation?.action !== 'chatgpt_login') {
      takeChatgptAuthorizationTab()?.close();
    }
    const issue = connectionIssue || actionIssue;
    setText('connection-error', issue);
    setVisible('connection-error', Boolean(issue));
    const notice = snapshot?.notice;
    if (notice?.state === 'ready' && notice.attempt) {
      githubAuthorizationWindow.contentWindow?.finishGitHubAuthorization?.(notice.attempt);
    }
    const scheduleReady = notice?.action === 'create_schedule' && notice.state === 'ready'
      && snapshot?.deployment?.state === 'ready';
    const confirmationNotice = notice?.action === 'confirmation_open';
    const busy = isBusy();
    const showNotice = Boolean(valueOf(notice?.message)) && !busy && !scheduleReady && !confirmationNotice
      && (!notice.action || !noticeViews[notice.action] || noticeViews[notice.action] === currentView());
    setText('result-notice', showNotice ? notice.message : '');
    setVisible('result-notice', showNotice);
    byId('result-notice').classList.toggle('error', problemStates.has(notice?.state));
    if (snapshot) {
      const {setup = {}, chatgpt = {}, github = {}, deployment = {}, obsidian = {}, operation} = snapshot;
      setSection('setup', setup, '已保存');
      setVisible('setup-message', setup.state !== 'ready');
      setSection('chatgpt', chatgpt, '已授权');
      const githubDisplay = github.state === 'ready' && github.workflow_scope === false
        ? {...github, state: 'needs_workflow_scope'} : github;
      setSection('github', githubDisplay, '已连接');
      reconcileTopics(setup);
      const repositoryUrl = renderAccounts(chatgpt, github, operation);
      renderDeployment(setup, github, deployment, repositoryUrl);
      renderObsidian(obsidian, github);
    }
    const activeAction = snapshot?.operation?.action || requestedAction;
    const canOpenConfirmation = snapshot?.deployment?.state === 'ready';
    const confirmationChecking = byId('deployment-state').dataset.state === 'checking';
    setSection('confirmation', {state: confirmationChecking ? 'checking'
      : canOpenConfirmation ? 'ready' : snapshot ? 'needs_setup' : ''}, '可打开');
    setVisible('confirmation-hint', !canOpenConfirmation);
    const openingConfirmation = busy && activeAction === 'confirmation_open';
    const confirmationResult = openingConfirmation ? actionLabels.confirmation_open
      : confirmationNotice && !busy ? valueOf(notice.message) : '';
    const confirmationPort = confirmationNotice && !busy && notice.state === 'ready'
      ? /^http:\/\/127\.0\.0\.1:([1-9][0-9]{3,4})$/.exec(valueOf(notice.url)) : null;
    externalLink('confirmation-link', confirmationPort && Number(confirmationPort[1]) >= 1024
      && Number(confirmationPort[1]) <= 65535 ? confirmationPort[0] : '');
    setText('confirmation-result', confirmationResult);
    setVisible('confirmation-feedback', Boolean(confirmationResult));
    byId('confirmation-result').classList.toggle('field-error', !busy && confirmationNotice && problemStates.has(notice.state));
    const activeMessage = valueOf(snapshot?.operation?.message) || actionLabels[activeAction] || '正在处理当前步骤…';
    setText('operation-message', activeMessage);
    setVisible('operation', busy && activeAction !== 'obsidian_choose_path'
      && activeAction !== 'x_tracker_recheck' && !openingConfirmation);
    for (const [action, button] of buttons) {
      button.disabled = busy || (!snapshot?.csrf && action !== 'check')
        || (action === 'confirmation_open' && !canOpenConfirmation)
        || (action === 'github_workflow_auth' && snapshot?.github?.can_authorize_workflow === false);
    }
    renderTopicControls();
    renderXTracker();
    renderScheduleControls();
  }

  async function refresh() {
    if (loadingStatus) return loadingStatus;
    loadingStatus = (async () => {
      try {
        const response = await fetch('/api/status', {cache: 'no-store', headers: {Accept: 'application/json'}});
        if (!response.ok) throw new Error('status');
        const data = await response.json();
        if (!data || !valueOf(data.csrf) || !data.setup) throw new Error('status payload');
        snapshot = data;
        connectionIssue = '';
      } catch {
        connectionIssue = '暂时无法读取本地工作台。确认启动命令仍在运行，再点右上角的「刷新」。';
        snapshot = null;
      } finally {
        loadingStatus = null;
        render();
      }
    })();
    return loadingStatus;
  }

  async function runAction(action, fields = {}) {
    if ((!buttons.has(action) && !['save_topics', 'create_schedule'].includes(action)) || isBusy()) return;
    actionIssue = '';
    if (!snapshot?.csrf) {
      await refresh();
      return;
    }
    if (action === 'chatgpt_login') {
      chatgptAuthorizationTab = window.open('about:blank', '_blank');
      if (chatgptAuthorizationTab) {
        chatgptAuthorizationTab.opener = null;
        chatgptAuthorizationTab.document.title = 'ResearchDesk · ChatGPT 授权';
        chatgptAuthorizationTab.document.body.textContent = '正在准备 ChatGPT 授权页面…';
      }
    }
    requestedAction = action;
    render();
    try {
      const response = await fetch('/api/action', {
        method: 'POST',
        headers: {'Content-Type': 'application/json', 'X-ResearchDesk-CSRF': snapshot.csrf},
        body: JSON.stringify({action, ...fields}),
      });
      if (response.ok) {
        if (action === 'save_topics') pendingTopics = fields.topics;
        if (action === 'create_schedule') pendingSchedule = fields.schedule;
      } else if (response.status === 400 && ['save_topics', 'create_schedule'].includes(action)) {
        const result = await response.json().catch(() => null);
        const message = valueOf(result?.error);
        if (action === 'save_topics') topicError(message || '无法保存研究方向，请检查名称后重试。');
        else scheduleError(message || '无法保存日程，请检查星期、时间和时区后重试。');
      } else {
        actionIssue = '本地工作台暂时无法接受此操作。请查看当前状态，再重试。';
      }
    } catch {
      actionIssue = '暂时无法提交此操作。请确认本地设置服务仍在运行。';
    } finally {
      if (loadingStatus) await loadingStatus;
      await refresh();
      requestedAction = null;
      render();
    }
  }

  async function copyValue(id, copied) {
    const element = byId(id);
    const value = element.textContent;
    if (!value) return;
    let message = copied;
    try {
      await navigator.clipboard.writeText(value);
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(element);
      selection?.removeAllRanges();
      selection?.addRange(range);
      message = '文字已选中，可用系统复制快捷键。';
    }
    announcementFade?.cancel();
    setText('announcement', message);
    const fade = byId('announcement').animate([{opacity: 1}, {opacity: 0}], {
      duration: 1000, easing: 'ease-in', fill: 'forwards',
    });
    announcementFade = fade;
    fade.onfinish = () => {
      if (announcementFade !== fade) return;
      setText('announcement', '');
      fade.cancel();
      announcementFade = null;
    };
  }

  for (const [action, button] of buttons) {
    button.addEventListener('click', () => runAction(action));
  }
  byId('topic-toggle').addEventListener('click', () => {
    topicEntryOpen = !topicEntryOpen;
    if (draftTopics.length) topicError('');
    renderTopicControls();
    if (topicEntryOpen) topicInput.focus();
  });
  topicInput.addEventListener('input', () => {
    topicError('');
    renderTopicControls();
  });
  topicInput.addEventListener('keydown', (event) => {
    if (event.key !== 'Enter' || event.isComposing || event.keyCode === 229) return;
    event.preventDefault();
    addTopic();
  });
  byId('topic-add').addEventListener('click', () => {
    addTopic();
    topicInput.focus();
  });
  byId('topic-editor').addEventListener('submit', (event) => {
    event.preventDefault();
    if (byId('topic-save').disabled) return;
    if (topicEntryOpen && valueOf(topicInput.value) && !addTopic()) return;
    if (draftTopics.length > 0) {
      topicError('');
      return runAction('save_topics', {topics: draftTopics.slice()});
    }
  });
  xTrackerInput.addEventListener('input', () => {
    xTrackerFeedback('');
    renderXTracker();
  });
  xTrackerInput.addEventListener('keydown', (event) => {
    if (event.key !== 'Enter' || event.isComposing || event.keyCode === 229) return;
    event.preventDefault();
    if (!byId('x-tracker-add').disabled) addXTrackerInput();
  });
  byId('x-tracker-add').addEventListener('click', () => {
    addXTrackerInput();
    xTrackerInput.focus();
  });
  xTrackerScheduled.addEventListener('change', () => {
    xTrackerDraft.scheduled = xTrackerScheduled.checked;
    xTrackerFeedback('');
    renderXTracker();
  });
  byId('x-tracker-reload').addEventListener('click', async () => {
    await refresh();
    const latest = snapshot?.x_tracker;
    if (!latest?.revision) return;
    resetXTrackerDraft(latest);
    xTrackerFeedback('已载入最新配置。');
    renderXTracker();
    xTrackerInput.focus();
  });
  byId('x-tracker-editor').addEventListener('submit', (event) => {
    event.preventDefault();
    return saveXTracker();
  });
  byId('schedule-edit').addEventListener('click', () => {
    scheduleEditorOpen = true;
    renderScheduleControls();
    scheduleDays[0].focus();
  });
  byId('schedule-cancel').addEventListener('click', () => {
    scheduleEditorOpen = false;
    scheduleEdited = false;
    scheduleError('');
    render();
    byId('schedule-edit').focus();
  });
  scheduleEditor.addEventListener('input', () => {
    scheduleEdited = true;
    scheduleError('');
    renderScheduleControls();
  });
  scheduleEditor.addEventListener('submit', (event) => {
    event.preventDefault();
    if (byId('schedule-submit').disabled) return;
    const weekly = scheduleDraft();
    const error = validateSchedule(weekly);
    scheduleError(error);
    if (!error) return runAction('create_schedule', {schedule: weekly});
  });
  byId('copy-and-authorize').addEventListener('click', () => {
    const attempt = snapshot?.operation?.attempt;
    if (!attempt || !byId('github-device-code').textContent) return;
    copyValue('github-device-code', '已复制 GitHub 设备码。');
    const opened = githubAuthorizationWindow.contentWindow?.openGitHubAuthorization?.(attempt);
    actionIssue = opened ? '' : '无法打开 GitHub 授权页。请允许向导打开新标签页后重试。';
    render();
  });
  byId('copy-path').addEventListener('click', () => copyValue('obsidian-path', '已复制阅读库路径。'));
  byId('confirmation-nav-button').addEventListener('click', () => {
    if (currentView() !== 'overview') {
      window.location.hash = '#overview';
      selectView();
    }
    runAction('confirmation_open');
  });
  window.addEventListener('hashchange', () => {
    selectView({focus: true});
    render();
  });

  async function poll() {
    await refresh();
    if (entryCheckPending && snapshot?.csrf) {
      if (snapshot.operation?.action === 'check') entryCheckPending = false;
      else if (!snapshot.operation) {
        entryCheckPending = false;
        await runAction('check');
        if (actionIssue || (snapshot?.operation && snapshot.operation.action !== 'check')) {
          entryCheckPending = true;
        }
      }
    }
    const checking = snapshot?.operation?.action === 'check' || requestedAction === 'check';
    window.setTimeout(poll, checking ? 500 : isBusy() ? 1500 : 4000);
  }
  document.addEventListener('visibilitychange', () => {
    if (!document.hidden) refresh();
  });
  populateTimezones();
  selectView();
  poll();
})();
