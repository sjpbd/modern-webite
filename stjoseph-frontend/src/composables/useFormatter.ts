export function useFormatter() {
    /**
     * Format a date string into a human-readable format
     * @param dateString ISO date string
     * @param options Intl.DateTimeFormatOptions
     */
    const formatDate = (
        dateString: string | null | undefined,
        options: Intl.DateTimeFormatOptions = {
            year: 'numeric',
            month: 'short',
            day: 'numeric',
        }
    ) => {
        if (!dateString) return '';
        try {
            const date = new Date(dateString);
            return new Intl.DateTimeFormat('en-US', options).format(date);
        } catch (e) {
            console.warn('Invalid date string:', dateString);
            return dateString;
        }
    };

    /**
     * Truncate text to a certain length
     */
    const truncate = (text: string | null | undefined, length: number = 100) => {
        if (!text) return '';
        if (text.length <= length) return text;
        return text.substring(0, length).trim() + '...';
    };

    /**
     * Format file size
     */
    const formatFileSize = (bytes: number | string | undefined) => {
        if (!bytes) return '0 B';
        const b = typeof bytes === 'string' ? parseInt(bytes) : bytes;
        if (isNaN(b)) return '0 B';
        const k = 1024;
        const sizes = ['B', 'KB', 'MB', 'GB', 'TB'];
        const i = Math.floor(Math.log(b) / Math.log(k));
        return parseFloat((b / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
    };

    return {
        formatDate,
        truncate,
        formatFileSize,
    };
}
