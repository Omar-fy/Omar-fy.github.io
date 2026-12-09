export const basePath = import.meta.env.BASE_URL.replace(/\/$/, '');
export const href = (path) => `${basePath}${path.startsWith('/') ? path : `/${path}`}`;
